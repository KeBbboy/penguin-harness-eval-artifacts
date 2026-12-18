# Reflexion buffer

## Trial 1 (2026-12-18T15:13:21Z)
- Build the answer from the template outward: list every required field and nested sub-object first, then resolve each one to a concrete record or policy clause before writing any JSON.
- Treat each requested deliverable (identifying records, affected window, cause, credit, owners, response artifacts) as an independent sub-answer and confirm each against the service records and attached policy text rather than letting one anchor the rest.
- For classification work, evaluate every item individually against all documented criteria, note the deciding criterion for each item, and derive any counts or summaries by recounting from the finished per-item list so item-level and summary fields agree.
- Compute every derived number explicitly from source values — timestamps, durations, rates, credit formulas, totals — step by step, and check boundary conditions, units, and rounding against the stated policy.
- Copy identifiers, names, owner assignments, and timestamps verbatim from the service output; never paraphrase, abbreviate, or normalize them.
- Before finalizing, validate the JSON key-by-key against the template: exact key names, nesting, value types, allowed values, and no missing or extra fields.

## Trial 2 (2026-12-18T15:21:11Z)
- For complaint-response packages, first extract every requirement named in the complaint and requirements text, then map each requirement to a concrete field in the template so no demanded artifact, owner, or policy element is dropped.
- Reconstruct the incident timeline from console records: list all candidate incidents and export jobs, then pin the failed window by matching job status, start/end timestamps, and the complaint's stated period; verify the window boundaries against the record times rather than assuming a whole-day or billing-period boundary.
- Distinguish root cause from symptom: trace the failure through the linked records (job error, dependency, change, or configuration entry) and select the cause the records chronologically and causally support, not the first error message encountered.
- Derive SLA credits by locating the exact eligibility clause and formula in the attached policy, then compute step by step from the stated base amount, outage duration, and any tier or cap, checking boundary conditions and rounding before writing the number.
- Take owner and contact assignments from the authoritative owner fields in the incident and service records, and copy names and identifiers verbatim; do not substitute on-call rosters, team names, or plausible-sounding defaults.
- Validate the finished JSON field by field against the template, confirming each nested requirement-referenced item traces to a specific record or policy clause and that no required key is left empty or generic.
