checks:
- id: contract-expanded-before-api
  check: Every required leaf path, with its type, nesting, unit, enum and date format, was written down from the template and the requirements before the first API call, and the question of extra keys was settled (disallowed unless stated).
- id: template-conformance
  check: The object holds exactly the template's keys at the template's depths, with correct types, units and enums, and parses as JSON with no prose around it.
- id: evidence-table-complete
  check: Every emitted value maps to a source endpoint, record id and field name; nothing was retyped from memory or from an intermediate summary.
- id: entity-disambiguation-named
  check: Each narrative entity resolved to exactly one record through id or foreign-key fields, with the second field used as discriminator recorded when names collided.
- id: incident-matches-window-and-service
  check: The chosen incident contains the failure window, matches the affected service or component, and its status fits a completed response; the rejected candidates and the reason are known.
- id: failed-run-set-explicit
  check: The failed runs were selected by incident or account plus a failure status plus the window, and their ids and count were fixed before the window was measured.
- id: sla-terms-read-not-assumed
  check: The SLA record's schedule, measurement rule, base, unit, rounding, cap and exclusions were read and applied as written, not inferred from the complaint.
- id: sla-credit-arithmetic
  check: Credit equals the schedule's rate applied to the recorded base over the measured duration in the schedule's unit; zero <= credit <= cap or base; tier bounds contain the duration; the arithmetic is stated in the credit note.
- id: times-explicit-and-recorded
  check: Every window is an explicit start and end timestamp copied from record fields in their own format and offset, with no duration-derived timestamps and no vague phrases.
- id: owners-from-fields
  check: Each owner or assignee is a person or team named in an owner, assignee or contact field, copied verbatim, with role or title where the record carries one.
- id: artifacts-grounded
  check: Every response artifact cites the established ids, dates, durations and figures in one or two sentences, with no restatement of the complaint, no apology and no filler.
- id: gap-fallback-honest
  check: Any unsupported leaf holds the closest recorded fact in the template's expected form; no invented id, cause, amount or date anywhere.
- id: output-path-and-format
  check: The JSON was written to the required path as the only deliverable, valid and parseable, with nothing outside the object.
