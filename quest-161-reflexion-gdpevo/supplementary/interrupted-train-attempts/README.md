# Interrupted Training Attempts — Sanitized Audit Records (Quest #161, PR #80)

Sanitized logs and `reflexion-records` snapshots for the 4 discarded interrupted Train attempts listed in
`experiments/reflexion-gdpevo-essential-3scenarios/README.md` (lines 157–160), together with empty-`H_0`
verification for the retained fresh-container restarts.

## Summary Table

| Attempt | Cause | Progress when stopped | Reflection written? | Harbor-collected logs | Missing (cancelled) | Retained restart started from empty `H_0`? |
| --- | --- | --- | --- | --- | --- | --- |
| [`service-ticket-resolution-train-3/`](./service-ticket-resolution-train-3/summary.json) | `http_503` | mid Trial 1 (train_002 answered; upstream HTTP 503 exhausted 6 retries) | No (stayed at empty `v1`, `58 B`, sha `79e6b9e2c65c...`) | 4 JSONL traces + `server.log` + `reflexion-records/` + verifier | None | Yes — `service-ticket-resolution-train-7` (2026-12-18T15:04:22Z), `v1` `reflections.md` = `58 B` (`79e6b9e2c65c...`) |
| [`financial-control-train-3/`](./financial-control-train-3/summary.json) | `http_503` | mid Trial 1 (train_002 answered, train_003 drafted; upstream HTTP 503 exhausted 6 retries during train_004) | No (stayed at empty `v1`, `58 B`, sha `79e6b9e2c65c...`) | 5 JSONL traces + `server.log` + `reflexion-records/` + verifier | None | Yes — `financial-control-train-4` (2026-12-14T11:22:23Z), `v1` `reflections.md` = `58 B` (`79e6b9e2c65c...`) |
| [`coverage-review-train-3/`](./coverage-review-train-3/summary.json) | `manual_stop` | mid Trial 2 (Trial 1 completed 88.42, reflection v2 written at 10:20:08Z, Trial 2 started; stopped via SIGTERM at 10:24:20Z) | Yes (`v2`, `1353 B`, sha `2cb1777f372a...`; discarded with container) | `server.log` + `reflexion-records/` (no traces) | agent/penguin/traces/*.jsonl (not collected by Harbor on SIGTERM CancelledError); token usage & penguin-cost-by-*.json (not collected by Harbor on SIGTERM CancelledError); verifier/training-summary.json (verifier did not run after SIGTERM CancelledError); agent/penguin-outcome.json (not written on SIGTERM CancelledError) | Yes — `coverage-review-train-4` (2026-12-14T10:51:29Z), `v1` `reflections.md` = `58 B` (`79e6b9e2c65c...`) |
| [`service-ticket-resolution-train-4/`](./service-ticket-resolution-train-4/summary.json) | `manual_stop` | mid Trial 1 (train_002 and train_003 answers written; stopped via SIGTERM at 10:24:20Z) | No (stayed at empty `v1`, `58 B`, sha `79e6b9e2c65c...`) | `server.log` + `reflexion-records/` (no traces) | agent/penguin/traces/*.jsonl (not collected by Harbor on SIGTERM CancelledError); token usage & penguin-cost-by-*.json (not collected by Harbor on SIGTERM CancelledError); verifier/training-summary.json (verifier did not run after SIGTERM CancelledError); agent/penguin-outcome.json (not written on SIGTERM CancelledError) | Yes — `service-ticket-resolution-train-7` (2026-12-18T15:04:22Z), `v1` `reflections.md` = `58 B` (`79e6b9e2c65c...`) |

## Empty-`H_0` Restart Guarantee

Every Harbor job launches a brand-new Docker container restored from the immutable clean
`train-state-<scenario>.tar.gz` whose `skills/reflexion-memory/reflections.md` is the 58-byte empty seed
(`# Reflexion buffer\n\nNo trials have been reflected on yet.\n`, SHA-256 `79e6b9e2c65cd8ecca83bb5ff5087e9779aab93900a2b20a5db4eb6bfe9b7f4b`).
Even for `coverage-review-train-3` (where Trial 1 finished and wrote `v2` before SIGTERM), that `v2` lived
only inside the cancelled job's container/submission directory; the retained restart `coverage-review-train-4`
started 27 minutes later (`2026-12-14T10:51:29Z`) from the exact 58-byte empty `H_0` buffer.
