# Penguin Harness Evaluation Artifacts

Pinned `traces/` and `states/` artifacts offloaded from [`Prism-Shadow/penguin-harness-benchmark`](https://github.com/Prism-Shadow/penguin-harness-benchmark) pull requests to keep the benchmark repository lightweight while preserving full auditability and byte-exact reproducibility.

All artifacts in this repository are pinned by annotated release tags (and their underlying commit SHAs referenced in each PR):

- `v1.0.0`: initial artifacts for Quests #169, #161, #113, and #160.
- `v1.1.0`: updates **only** Quest #161. It replaces the `service-ticket-resolution` evolved `states/` and `traces/` with the strict cumulative `K=3` re-run and adds `quest-161-reflexion-gdpevo/supplementary/financial-control-round3-fixed-v3-verification/` (the judge-free `train_005` task and the fixed-`v3` state behind the `financial-control` Round 3 re-verification). All other folders are byte-identical to `v1.0.0`, and `v1.0.0` is unchanged.
- `v1.2.0`: updates **only** line 15 of `quest-161-reflexion-gdpevo/experiments/reflexion-gdpevo-essential-3scenarios/gdpevo-essential-coverage-review-evolved-wuddy-deepseek-flash-1017-20261214/traces/test-memory-reads.jsonl` so `coverage-review` evolved rep 3 `test-005` matches the retained first-run trial (`coverage-review-test-005__ey6tNqg`, score `0.0`, `requests=20`) under the benchmark repository retry policy. All other files are byte-identical to `v1.1.0`; `v1.0.0` and `v1.1.0` are unchanged.
- `v1.3.0`: adds (1) 2 sanitized loading-evidence samples (`baseline-loading-sample.json`, `evolved-loading-sample.json`) under `quest-113-hle-diamond/.../traces/` for PR #82, and (2) exact plain-text candidate snapshots and unified diffs relative to parent (`coverage-review` `v3-package/` + `v3-vs-v2.patch`; `service-ticket-resolution` `v2-package/` + `v2-vs-v1.patch` and `v3-package/` + `v3-vs-v2.patch`, with `SHA256SUMS`) under `quest-160-dgm-gdpevo/.../candidates/` for PR #83. All existing files from `v1.2.0` are unchanged; `v1.0.0`, `v1.1.0`, and `v1.2.0` remain immutable.
- `v1.4.0`: regenerates the three `quest-160-dgm-gdpevo/.../candidates/*.patch` files with `git diff` (fixing missing trailing-newline concatenation in `coverage-review/candidates/v3-vs-v2.patch`) and refreshes their `SHA256SUMS` so `git apply --check` passes cleanly inside `states/frozen-package/`. All other files are byte-identical to `v1.3.0`; earlier tags `v1.0.0`–`v1.3.0` remain immutable.
- `v1.5.0`: adds `fixed-loading-verify-sample.json` under `quest-113-hle-diamond/.../traces/` documenting single-trial Trace verification that adding `system_config.yaml` to `agent_state_tar` preserves `AGENTS.md` and triggers a pre-solve `read_file` of `skills/hle-reasoning/SKILL.md` (`64b46c59...`). All earlier files and tags `v1.0.0`–`v1.4.0` remain unchanged.

## Artifact Inventory & Mapping

| Quest | Benchmark PR | Artifacts Folder in This Repo | Target Path in `penguin-harness-benchmark` | Files |
| --- | --- | --- | --- | ---: |
| Quest #169 (Blocker Disclosure ZH) | [PR #77](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/77) | `quest-169-blocker-disclosure/` | `experiments/blocker-disclosure-zh/<exp-id>/{train-1,test}/traces/` | 300 (`75` train + `225` test) |
| Quest #161 (Reflexion GDPEvo Essential) | [PR #80](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/80) | `quest-161-reflexion-gdpevo/` (use `v1.2.0`) | `experiments/reflexion-gdpevo-essential-3scenarios/<exp-id>/{traces,states}/` (+ `supplementary/`, not unpacked into the benchmark repo) | 87 (`27` states + `10` traces + `50` supplementary) |
| Quest #113 (HLE-Diamond SkillOpt) | [PR #82](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/82) | `quest-113-hle-diamond/` (use `v1.3.0`) | `experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/{states,traces}/` | 4 (`2` states + `2` sanitized loading samples) |
| Quest #160 (DGM GDPEvo Essential) | [PR #83](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/83) | `quest-160-dgm-gdpevo/` (use `v1.4.0`) | `experiments/dgm-gdpevo-essential-3scenarios/<exp-id>/{traces,states,candidates}/` | 83 (`57` states + `9` traces + `17` candidate snapshots/patches) |

## Quick Download & Unpack Commands

Run each command from the root of your `penguin-harness-benchmark` checkout. Each command extracts the quest's `traces/` and/or `states/` directly into their exact relative paths under `experiments/`.

> **Commit pinning:** To pin by exact 40-character commit SHA instead of tag `v1.0.0`, replace `refs/tags/v1.0.0.tar.gz` with `<COMMIT_SHA>.tar.gz` and `penguin-harness-eval-artifacts-1.0.0` with `penguin-harness-eval-artifacts-<COMMIT_SHA>` (or replace `v1.0.0` with `<COMMIT_SHA>` in raw URLs).

### Quest #169 — Blocker Disclosure ZH ([PR #77](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/77))

```bash
curl -fsSL https://github.com/KeBbboy/penguin-harness-eval-artifacts/archive/refs/tags/v1.0.0.tar.gz \
  | tar -xz --strip-components=2 penguin-harness-eval-artifacts-1.0.0/quest-169-blocker-disclosure/experiments
```

### Quest #161 — Reflexion GDPEvo Essential ([PR #80](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/80))

```bash
curl -fsSL https://github.com/KeBbboy/penguin-harness-eval-artifacts/archive/refs/tags/v1.2.0.tar.gz \
  | tar -xz --strip-components=2 penguin-harness-eval-artifacts-1.2.0/quest-161-reflexion-gdpevo/experiments
```

### Quest #113 — HLE-Diamond SkillOpt ([PR #82](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/82))

Unpack via archive:

```bash
curl -fsSL https://github.com/KeBbboy/penguin-harness-eval-artifacts/archive/refs/tags/v1.0.0.tar.gz \
  | tar -xz --strip-components=2 penguin-harness-eval-artifacts-1.0.0/quest-113-hle-diamond/experiments
```

Or download directly via raw URLs and verify SHA-256:

```bash
mkdir -p experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states
curl -fsSL -o experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states/frozen-state.tar.gz \
  https://raw.githubusercontent.com/KeBbboy/penguin-harness-eval-artifacts/v1.0.0/quest-113-hle-diamond/experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states/frozen-state.tar.gz
curl -fsSL -o experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states/SHA256SUMS \
  https://raw.githubusercontent.com/KeBbboy/penguin-harness-eval-artifacts/v1.0.0/quest-113-hle-diamond/experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states/SHA256SUMS
(cd experiments/hle-diamond-reasoning-50/hle-diamond-reasoning-50-skillopt-wuddy-deepseek-flash-1017-20261214/states && sha256sum -c SHA256SUMS)
```

### Quest #160 — DGM GDPEvo Essential ([PR #83](https://github.com/Prism-Shadow/penguin-harness-benchmark/pull/83))

```bash
curl -fsSL https://github.com/KeBbboy/penguin-harness-eval-artifacts/archive/refs/tags/v1.0.0.tar.gz \
  | tar -xz --strip-components=2 penguin-harness-eval-artifacts-1.0.0/quest-160-dgm-gdpevo/experiments
```

## Checksum Verification

Every `states/` directory includes a `SHA256SUMS` manifest. After unpacking, you can verify all state manifests at once:

```bash
find experiments -name SHA256SUMS -execdir sha256sum -c SHA256SUMS \;
```