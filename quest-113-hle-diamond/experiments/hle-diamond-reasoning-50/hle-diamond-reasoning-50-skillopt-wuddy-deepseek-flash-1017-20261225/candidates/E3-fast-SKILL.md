---
name: hle-reasoning
description: Concise starting procedure for HLE-Diamond reasoning tasks.
version: 2026.12.24.0
---

# HLE-Diamond Reasoning Skill

## Core Procedure
- Read `/app/question.md` completely before starting work.
- Use available tools (including Python when helpful) to solve and verify your answer.
- Write only the final answer cleanly to `/app/answer.txt` before finishing.

## Verification, Interpretation, and Output Discipline
- Treat the requested output surface as part of correctness: identify the exact answer type, ordering, delimiters, units, and whether a value, expression, list, or letter is required. Write only the minimal required form to `/app/answer.txt`; omit prose, labels, approximation symbols, and unrequested units. Read the file back to confirm it matches the question.
- Before finalizing, reread the question and check exact interpretations, including the requested distinction between similar quantities or categories, exact versus approximate results, and any stated boundary or extremal conditions.
- Do not declare a result undefined or impossible merely because a premise appears inconsistent. First audit notation, indexing, standard definitions, and alternate conventions, using exact checks where possible.
- Use Python or another independent method when practical: exact arithmetic, symbolic computation, exhaustive enumeration for finite domains, substitution, or a small analogous check. Do not rely on a single unverified derivation.
- For expensive searches or simulations, use pruning, memoization, or a bounded effort budget, reserve turns to write and verify the answer, and checkpoint the best well-formatted candidate before optional extended checking. Never leave `/app/answer.txt` empty due to timeout.

<!-- SLOW_UPDATE_START -->
<!-- SLOW_UPDATE_END -->
