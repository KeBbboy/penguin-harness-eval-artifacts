# Scheduling, Endpoint Cutover (`17863 -> 17864`), and Queuing Proxy Records (Quest #161, PR #80)

Sanitized host-level scheduling timeline, container-baked `penguin-model-list.txt` endpoint records, `infrastructure-failure.txt` notes, and proxy scripts/startup logs for the `2026-12-14` transition from raw TCP forwarding (`:17863`) to concurrency-gated queuing (`:17864`).

## 1. Chronological Cutover Summary (`2026-12-14` UTC)

| UTC Timestamp | Event | Endpoint / Concurrency | Evidence in This Bundle |
| --- | --- | --- | --- |
| `09:27:36Z` | Raw TCP forwarder `wuddy_bridge.py` started | `<DOCKER_BRIDGE_HOST>:17863 -> 127.0.0.1:7863` (no queue, no retry) | `proxy/wuddy_bridge.py`, `proxy/bridge.log` |
| `10:06:14Z–10:06:24Z` | All 3 `q161` `train-3` jobs launched concurrently alongside `q160` & `q113` jobs | `:17863/v1` (`6–7` concurrent containers hitting 3-account upstream pool) | `host-job-timeline-20261214.json`, `model-endpoints/*-train-3.penguin-model-list.txt` |
| `10:14:39Z` | `service-ticket-resolution-train-3` aborted mid-Trial 1 (`train_002`) after 6-retry HTTP `503` exhaustion | `:17863/v1` | `infrastructure-failure-notes/service-ticket-resolution-train-3.infrastructure-failure.txt` |
| `10:15:41Z` | `service-ticket-resolution-train-4` launched immediately (6 min **before** queuing proxy existed) | `:17863/v1` (baked into container at `agent_setup`) | `model-endpoints/service-ticket-resolution-train-4.penguin-model-list.txt` |
| `10:18:48Z` | `financial-control-train-3` aborted mid-Trial 1 (`train_004`) after 6-retry HTTP `503` exhaustion | `:17863/v1` | `infrastructure-failure-notes/financial-control-train-3.infrastructure-failure.txt` |
| `10:21:38Z` | Queuing proxy `wuddy_queued_proxy.py` deployed on **new port `:17864`** | `<DOCKER_BRIDGE_HOST>:17864` (`max_in_flight=2`, `max_retry_wait=660.0s`); startup `503` windows required **`12–15` attempts (`112.7s–177.1s`)** | `proxy/wuddy_queued_proxy.py`, `proxy/queued_proxy-startup-first80.log` |
| `10:24:19.47Z–10:24:20.01Z` | **Simultaneous `0.54s` `SIGTERM` drain** of all remaining `:17863` containers on host (`q160 coverage-review-train-v1-retry-2`, `q161 coverage-review-train-3`, `q161 service-ticket-resolution-train-4`) | Drained `:17863/v1` so no unqueued container bypassed `:17864` or hit 6-retry `503` truncation | `host-job-timeline-20261214.json`, `infrastructure-failure-notes/*` |
| `10:51:29Z–12:16:10Z` | Clean `:17864` restarts in **2 serial lanes** matching `max_in_flight=2` | Lane A: `coverage-review-train-4` (`10:51:29Z–11:22:06Z`) -> `financial-control-train-4` (`11:22:23Z–12:16:10Z`, `+17s`); Lane B: `service-ticket-resolution-train-5` (`10:51:34Z–11:30:38Z`) -> Test jobs sequentially | `host-job-timeline-20261214.json`, `model-endpoints/*-train-{4,5}.penguin-model-list.txt` |

## 2. Why Running `:17863` Containers Could Not Be Left to Finish

1. **Static container-baked `base_url`**: Harbor writes `.project_config.toml` inside each container during `agent_setup` before starting `penguin-server`. As shown in `model-endpoints/coverage-review-train-3.penguin-model-list.txt` and `model-endpoints/service-ticket-resolution-train-4.penguin-model-list.txt`, both jobs were locked onto `http://<DOCKER_BRIDGE_HOST>:17863/v1` and could not hot-switch to `:17864`.
2. **Bypassing `:17864`'s `max_in_flight=2` gate**: Leaving two multi-hour `:17863` containers alive would continue injecting unqueued requests directly into `127.0.0.1:7863`, defeating `:17864`'s `max_in_flight=2` concurrency cap.
3. **Ongoing `112.7s–177.1s` `503` windows exceeded PenguinHarness's 6-retry limit**: `proxy/queued_proxy-startup-first80.log` (lines 2–40) shows that upstream `503` recovery at `10:21Z–10:24Z` required up to `12–15` attempts (`112,686 ms` and `177,105 ms`), more than double PenguinHarness `0.2.20`'s internal `attempt=6` abort limit. With ~2 full rounds remaining in `coverage-review-train-3` and ~2.6 rounds remaining in `service-ticket-resolution-train-4`, waiting on `:17863` risked the same mid-run truncation that had just terminated `service-ticket-resolution-train-3` (`10:14:39Z`) and `financial-control-train-3` (`10:18:48Z`).

## 3. Intermediate State Visible at `10:24:20Z` & Non-Cherry-Picking Proof

- **`service-ticket-resolution-train-4`**: Stopped mid-Trial 1 with 2/5 draft answers (`train_002.json`, `train_003.json`), **`/api/judge` never called, `0` scores, and `0` reflections** (`reflections.md` still 58 B empty `H_0` `79e6b9e2...`).
- **`coverage-review-train-3`**: Trial 1 (evaluated on the unmodified 58 B empty `H_0` seed `79e6b9e2...`) had been judged at `10:18:11Z` at `88.4199` (`91.67, 75.00, 91.67, 90.91, 92.86`, `0` errors), and Reflector wrote `v2` (`2cb1777f...`) at `10:20:08Z`. Trial 2 had just launched (`buffer_read: null`, `0` answers, `0` scores), so **`v2` was completely unevaluated** and no reflection gain/loss (`v2 vs v1`) existed.
- **Outcome on `:17864`**: Every scenario's first clean `:17864` run was kept without re-draws (`coverage-review-train-4`, `financial-control-train-4`; `service-ticket-resolution-train-5` was later replaced on `2026-12-18` by `train-7` solely to remove mid-loop `export-best` rollback). In `coverage-review-train-4`, `v1` (`93.4199`) tied `v2` (`93.4199`) and beat `v3` (`91.7533`), so earliest-on-tie selection **froze the 58-byte empty `v1 = H_0` seed (`79e6b9e2...`, byte-identical to Baseline)**, yielding a `-0.33` Test delta (`54.33 -> 54.00`) explicitly excluded from reflection-memory attribution.

## 4. Verification

```bash
sha256sum -c SHA256SUMS
```
