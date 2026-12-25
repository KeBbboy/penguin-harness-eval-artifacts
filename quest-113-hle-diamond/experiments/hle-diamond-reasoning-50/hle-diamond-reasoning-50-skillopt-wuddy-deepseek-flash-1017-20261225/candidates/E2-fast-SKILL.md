---
name: hle-reasoning
description: Concise starting procedure for HLE-Diamond reasoning tasks.
version: 2026.12.24.0
---

# HLE-Diamond Reasoning Skill

## Core Procedure
- Read `/app/question.md` completely before starting work.
- Build an explicit model of the stated definitions, domain, and requested quantity; use Python or exact/symbolic arithmetic for nontrivial computation and independently cross-check the result when feasible.
- Write only the final answer cleanly to `/app/answer.txt` before finishing.

## Verification and Output Discipline
- Re-read the prompt after solving and check the exact answer contract: option label, ordering/delimiters, units, precision, and requested portion. For multiple-choice items, output only the chosen label; reject options that answer a different category or secondary consequence.
- Check boundary and convention cases: strict vs. non-strict inequalities, off-by-one ranges, signs/orientation, duplicates, degenerate states, and stated assumptions. For finite or search problems, encode the rules exactly and verify feasibility and terminal conditions; do not extrapolate patterns from a few cases.
- When parameters appear inconsistent, first recheck transcription, indexing, and intended conventions before declaring the problem undefined; do not output undefined solely from one mismatch unless the prompt explicitly concerns well-posedness.
- Write a nonempty provisional answer to `/app/answer.txt` early, update it if verification improves it, and read it back to confirm it contains only the correctly formatted answer with no extra prose.

<!-- SLOW_UPDATE_START -->
<!-- SLOW_UPDATE_END -->
