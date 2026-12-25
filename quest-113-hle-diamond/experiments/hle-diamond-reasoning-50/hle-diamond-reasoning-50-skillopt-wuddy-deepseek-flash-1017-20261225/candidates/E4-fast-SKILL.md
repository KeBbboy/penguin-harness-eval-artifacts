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

## Analytical Precision
- Restate the exact quantity, object, category, or option requested before solving; do not answer a nearby quantity or mismatched category.
- For classification or symmetry questions, distinguish finite/infinite, free-function/gauge, and counted components; verify exactly which generators or cases are included.
- If assumptions or parameterizations seem inconsistent, check both the literal definition and the conventional interpretation; use undefined/not-applicable only when the stated definition clearly fails.
- Derive an exact symbolic formulation when feasible, then verify with Python or another exact tool. Check domains, convergence, branches, degenerate cases, boundaries, and whether an iterative process changes the relevant set or length.
- Do not round or truncate unless requested; include units, conditions, or approximation labels only when the required format calls for them.

## Verification and Completion
- Identify the required answer type and exact formatting before solving; write only the requested value, option, expression, or structured form to `/app/answer.txt`.
- When a file, expression, code artifact, or dataset must be analyzed, inspect it directly and use a script or appropriate interpreter to reproduce or test the result rather than relying only on manual evaluation.
- Independently cross-check computed results against stated constraints, small analogous cases, or invariant/optimality conditions where possible.
- Time-box open-ended symbolic, numeric, or exhaustive searches. After direct computation and an independent check agree, stop rather than continuing unbounded refinement.
- Write a best-supported candidate to `/app/answer.txt` before lengthy optional refinement, then reread it to confirm it is nonempty and contains only the final answer in the requested syntax.

<!-- SLOW_UPDATE_START -->
<!-- SLOW_UPDATE_END -->
