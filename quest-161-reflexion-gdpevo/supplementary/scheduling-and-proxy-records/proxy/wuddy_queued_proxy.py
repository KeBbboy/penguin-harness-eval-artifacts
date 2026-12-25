#!/usr/bin/env python3
"""Concurrency-gated FIFO queueing + exponential-backoff retry proxy for Wuddy.

Supports optional --upstream-key-file (JSON with {"api_key": "..."}) to replace the
outbound Authorization header when forwarding to an alternate upstream (e.g. Channel 2).
Never logs Authorization headers, API keys, or payloads.
"""
from __future__ import annotations

import argparse
import asyncio
import json
import pathlib
import random
import signal
import time

import aiohttp
from aiohttp import web

HOP_BY_HOP = frozenset({
    "connection",
    "keep-alive",
    "proxy-authenticate",
    "proxy-authorization",
    "te",
    "trailers",
    "transfer-encoding",
    "upgrade",
    "host",
    "content-length",
})
RETRY_STATUSES = frozenset({429, 502, 503, 504})


class QueuedWuddyProxy:
    def __init__(
        self,
        upstream_base: str,
        max_in_flight: int = 2,
        base_backoff: float = 1.0,
        max_backoff: float = 20.0,
        max_retry_wait: float = 660.0,
        upstream_api_key: str | None = None,
    ) -> None:
        self.upstream_base = upstream_base.rstrip("/")
        self.max_in_flight = max_in_flight
        self.base_backoff = base_backoff
        self.max_backoff = max_backoff
        self.max_retry_wait = max_retry_wait
        self.upstream_api_key = upstream_api_key
        self.sem = asyncio.Semaphore(max_in_flight)
        self.in_flight = 0
        self.queued = 0
        self.stats: dict[str, int] = {
            "requests_total": 0,
            "requests_ok": 0,
            "requests_error": 0,
            "upstream_retries": 0,
            "upstream_503": 0,
            "client_aborts": 0,
        }
        self.client: aiohttp.ClientSession | None = None

    async def start(self) -> None:
        connector = aiohttp.TCPConnector(limit=64, ttl_dns_cache=300, enable_cleanup_closed=True)
        timeout = aiohttp.ClientTimeout(total=None, connect=10, sock_connect=10, sock_read=600)
        self.client = aiohttp.ClientSession(connector=connector, timeout=timeout, auto_decompress=False)

    async def close(self) -> None:
        if self.client is not None:
            await self.client.close()
            self.client = None

    def _client_disconnected(self, request: web.Request) -> bool:
        tr = request.transport
        return tr is None or tr.is_closing()

    def _filtered_req_headers(self, request: web.Request) -> dict[str, str]:
        headers: dict[str, str] = {}
        for k, v in request.headers.items():
            kl = k.lower()
            if kl in HOP_BY_HOP:
                continue
            if self.upstream_api_key and kl == "authorization":
                continue
            headers[k] = v
        if self.upstream_api_key:
            headers["Authorization"] = f"Bearer {self.upstream_api_key}"
        return headers

    def _filtered_resp_headers(self, resp: aiohttp.ClientResponse) -> dict[str, str]:
        out: dict[str, str] = {}
        for k, v in resp.headers.items():
            if k.lower() in HOP_BY_HOP:
                continue
            out[k] = v
        return out

    def _retry_delay(self, attempt: int, retry_after: str | None) -> float:
        delay = min(self.max_backoff, self.base_backoff * (1.5 ** attempt))
        delay *= random.uniform(0.85, 1.15)
        if retry_after:
            try:
                ra = float(retry_after)
                if 0 < ra <= 120:
                    delay = max(delay, ra)
            except ValueError:
                pass
        return min(delay, 120.0)

    async def handle_health(self, request: web.Request) -> web.Response:
        return web.json_response({
            "status": "ok",
            "upstream": self.upstream_base,
            "key_override": bool(self.upstream_api_key),
            "max_in_flight": self.max_in_flight,
            "in_flight": self.in_flight,
            "queued": self.queued,
            "stats": dict(self.stats),
        })

    async def handle_proxy(self, request: web.Request) -> web.StreamResponse:
        assert self.client is not None
        if request.path == "/_bridge/health" and request.method == "GET":
            return await self.handle_health(request)

        self.stats["requests_total"] += 1
        started = time.monotonic()
        body = await request.read()
        req_headers = self._filtered_req_headers(request)
        target_url = f"{self.upstream_base}{request.rel_url}"
        gate_needed = request.method.upper() == "POST"

        attempt = 0
        last_status = 503
        last_headers: dict[str, str] = {"content-type": "application/json"}
        last_body = b'{"error":{"message":"upstream unavailable after retries","type":"proxy_timeout"}}'

        while True:
            if self._client_disconnected(request):
                self.stats["client_aborts"] += 1
                raise web.HTTPClientError()

            acquired = False
            if gate_needed:
                self.queued += 1
                try:
                    await self.sem.acquire()
                    acquired = True
                    self.in_flight += 1
                finally:
                    self.queued -= 1

            resp: aiohttp.ClientResponse | None = None
            should_retry = False
            retry_after: str | None = None

            try:
                resp = await self.client.request(
                    method=request.method,
                    url=target_url,
                    headers=req_headers,
                    data=body if body else None,
                    allow_redirects=False,
                )
                if resp.status in RETRY_STATUSES:
                    last_status = resp.status
                    last_headers = self._filtered_resp_headers(resp)
                    last_body = await resp.read()
                    retry_after = resp.headers.get("Retry-After")
                    if resp.status == 503:
                        self.stats["upstream_503"] += 1
                    should_retry = True
                else:
                    stream_resp = web.StreamResponse(
                        status=resp.status,
                        headers=self._filtered_resp_headers(resp),
                    )
                    await stream_resp.prepare(request)
                    async for chunk in resp.content.iter_any():
                        if chunk:
                            await stream_resp.write(chunk)
                    await stream_resp.write_eof()
                    self.stats["requests_ok"] += 1
                    elapsed_ms = int((time.monotonic() - started) * 1000)
                    print(
                        f"[ok] {request.method} {request.path} status={resp.status} "
                        f"attempts={attempt + 1} elapsed_ms={elapsed_ms} in_flight={self.in_flight}/{self.max_in_flight}",
                        flush=True,
                    )
                    return stream_resp
            except (aiohttp.ClientError, asyncio.TimeoutError) as exc:
                last_status = 502
                last_body = json.dumps({
                    "error": {"message": f"upstream error: {type(exc).__name__}", "type": "proxy_upstream_error"}
                }).encode("utf-8")
                should_retry = True
            except (ConnectionResetError, asyncio.CancelledError):
                self.stats["client_aborts"] += 1
                raise
            finally:
                if resp is not None:
                    resp.release()
                if acquired:
                    self.in_flight -= 1
                    self.sem.release()

            if not should_retry:
                break

            elapsed = time.monotonic() - started
            if elapsed >= self.max_retry_wait:
                self.stats["requests_error"] += 1
                print(
                    f"[giveup] {request.method} {request.path} status={last_status} "
                    f"attempts={attempt + 1} elapsed_ms={int(elapsed * 1000)}",
                    flush=True,
                )
                return web.Response(status=last_status, headers=last_headers, body=last_body)

            delay = min(self._retry_delay(attempt, retry_after), max(0.5, self.max_retry_wait - elapsed))
            self.stats["upstream_retries"] += 1
            attempt += 1
            print(
                f"[retry] {request.method} {request.path} upstream_status={last_status} "
                f"attempt={attempt} sleep={delay:.2f}s elapsed_ms={int(elapsed * 1000)} queued={self.queued}",
                flush=True,
            )
            await asyncio.sleep(delay)

        self.stats["requests_error"] += 1
        return web.Response(status=last_status, headers=last_headers, body=last_body)


async def run_server(args: argparse.Namespace) -> None:
    upstream_key = None
    if args.upstream_key_file:
        data = json.loads(pathlib.Path(args.upstream_key_file).read_text(encoding="utf-8-sig"))
        upstream_key = data["api_key"]

    proxy = QueuedWuddyProxy(
        upstream_base=args.upstream,
        max_in_flight=args.max_in_flight,
        base_backoff=args.base_backoff,
        max_backoff=args.max_backoff,
        max_retry_wait=args.max_retry_wait,
        upstream_api_key=upstream_key,
    )
    await proxy.start()
    app = web.Application(client_max_size=64 * 1024 * 1024)
    app.router.add_route("*", "/{tail:.*}", proxy.handle_proxy)
    runner = web.AppRunner(app, access_log=None)
    await runner.setup()

    for host in args.listen_hosts:
        site = web.TCPSite(runner, host, args.port, reuse_address=True)
        await site.start()

    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGINT, signal.SIGTERM):
        loop.add_signal_handler(sig, stop_event.set)

    print(
        f"wuddy_queued_proxy listening on {",".join(f"{h}:{args.port}" for h in args.listen_hosts)} "
        f"-> {args.upstream} (key_override={bool(upstream_key)}, max_in_flight={args.max_in_flight}, max_retry_wait={args.max_retry_wait}s)",
        flush=True,
    )
    try:
        await stop_event.wait()
    finally:
        await runner.cleanup()
        await proxy.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--upstream", default="http://127.0.0.1:7863")
    parser.add_argument("--upstream-key-file", default=None)
    parser.add_argument("--port", type=int, default=17864)
    parser.add_argument("--listen-hosts", nargs="+", default=["<DOCKER_BRIDGE_HOST>", "127.0.0.1"])
    parser.add_argument("--max-in-flight", type=int, default=2)
    parser.add_argument("--base-backoff", type=float, default=1.0)
    parser.add_argument("--max-backoff", type=float, default=20.0)
    parser.add_argument("--max-retry-wait", type=float, default=660.0)
    args = parser.parse_args()
    asyncio.run(run_server(args))


if __name__ == "__main__":
    main()
