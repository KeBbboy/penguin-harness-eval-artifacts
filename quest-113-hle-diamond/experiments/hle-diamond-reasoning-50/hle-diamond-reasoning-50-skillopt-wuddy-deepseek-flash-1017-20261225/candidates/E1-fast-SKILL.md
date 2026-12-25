---
name: hle-reasoning
description: Concise starting procedure for HLE-Diamond reasoning tasks.
version: 2026.12.24.0
---

# HLE-Diamond Reasoning Skill

## Core Procedure
- Read `/app/question.md` completely, including every choice, referenced local file, and output constraint, before substantive work. Determine the required answer representation up front (option letter, exact value/expression, ordered set/list, units, rounding, capitalization); omit `≈`, caveats, labels, prose, and unsupported units unless explicitly requested.
- Before calculating, state the governing definition or equation and confirm transcription, symbols, domains, quantifiers, and the exact quantity requested. Use Python, exact rational/symbolic arithmetic, or an appropriate solver/interpreter when feasible; cross-check with an independent derivation, precision/interval check, or bounded exhaustive search, and explicitly test signs, ordering, boundaries, indexing, duplicates, cycles/fixed points, and degeneracies.
- Treat `/app/answer.txt` as authoritative: checkpoint the best-supported candidate early, then read the file back to confirm the exact serialized answer. Keep only the final payload, with no Markdown fences, labels, explanations, or stray commentary; overwrite only when later verification improves confidence, and never finish or time out with an empty file.

## Execution Discipline
- For exhaustive, numeric, or game-tree work, set a time/node cap, prune or use formulas, and batch checks into compact scripts that print decisive results. When repeated attempts stop improving confidence or a tool/service is unavailable, change strategy or commit the best-supported result rather than retrying identically.
- For multiple-choice questions, test every option against the stem's explicit mechanisms, qualifiers, and idealizations; eliminate options contradicted by stated conditions rather than relying on keyword association.
- If data appear inconsistent with a named definition, first check transcription and alternate conventions; unless the prompt asks about well-definedness, do not default to “undefined” from a discrepancy—compute under the most defensible intended interpretation.

<!-- SLOW_UPDATE_START -->
<!-- SLOW_UPDATE_END -->
