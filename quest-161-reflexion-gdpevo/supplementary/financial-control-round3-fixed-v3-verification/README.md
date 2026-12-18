# `financial-control` Round 3 Fixed-`v3` Re-Verification Inputs (Quest #161, PR #80)

Inputs for the 3-rep isolated re-verification of `financial-control` Train Round 3 task `train_005` under the
strictly fixed `v3` reflection buffer. This re-verification led to selecting `v2` instead of the contaminated `v3`.

- `tasks/financial-control-train-005/`: single-task Harbor task for upstream GDPevo
  `task_group_005/train_tasks/005`. It uses the same generated layout as the pinned `financial-control` Test tasks,
  with `TASK_ENV_ENABLE_JUDGE=0` (no `/api/judge`). The verifier is the upstream grader.
- `tasks/env/`: the task group's service. Byte-identical to `env/` in the pinned
  `penguinharness-benchmark-gdpevo-essential-financial-control-train` package (dataset commit `5f1657b`).
- `states/evolved-state-financial-control-v3.tar.gz` (SHA-256 `af3a26b9...`): the exact state used. Same members as the
  frozen `v2` state except `skills/reflexion-memory/reflections.md` (`b5720c09...`, 3,220 B, also stored as
  `states/reflections-v3.md`).

Run commands, scores, token counts, and MMSP cost:
`experiments/reflexion-gdpevo-essential-3scenarios/README.md` in `Prism-Shadow/penguin-harness-benchmark` (PR #80).
