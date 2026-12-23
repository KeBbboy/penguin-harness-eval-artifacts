# Harness — Strategy

Solve the task directly from its statement. This task class is an evidence-retrieval and derivation job: a payload narrative makes claims about a customer's or an enterprise client's failure, the support console API holds the authoritative records, and a strict JSON template fixes the shape of the answer. Every emitted value is either a field copied verbatim from a record or a figure computed by a stated policy formula over recorded values. Work in this order and do not skip a step.

## 0. Working notes you keep
Keep two tables while working (in your reasoning, not in the deliverable):

- the contract table from step 1, one row per required leaf;
- the evidence table, one row per emitted value: value, source endpoint, record id, field name.

No value enters the answer that is not in the evidence table. Retype nothing from memory: copy ids, codes, names and timestamps by re-reading the fetched JSON, not from an earlier summary of it.

## 1. Fix the contract first
Read answer_template.json, response_requirements.json and prompt.txt before any API call. Expand the template into a flat list of leaf paths, and for each leaf record: type (string, number, boolean, array, object), nesting depth, unit (currency, minutes, hours, percent, count), allowed enum values, and whether prose is expected. Also settle these before querying:

- whether additional keys are permitted (default: no — emit exactly the template's keys at the template's depths);
- array cardinality and element shape: an owners array may be an array of objects with name and role, not an array of plain names;
- the demanded date/time format (ISO 8601 with offset, or date only) and its time zone;
- any length, tone, or do-not-restate-the-complaint constraint on prose leaves.

The deliverable is that object and nothing else: no commentary, no wrapper, no Markdown fence.

## 2. Convert the narrative into questions
List every identifier in the complaint and prompt — organization, account number, ticket or case number, plan name, device, error string, dates, window, amounts — and every claim it makes (the export failed, service was down for hours, we are owed a credit, nobody told us, someone is responsible). Map each claim to the template leaf that must answer it and to the collection that would hold that record. Claims are hypotheses to test; the answer reports what the records show.

## 3. Catalogue, then collections, then records
Call GET /api/catalog first to learn the collection names and their field names, then list whole collections instead of guessing ids. Cheap and reliable: /api/enterprise/accounts, /api/enterprise/incidents, /api/enterprise/export-runs, /api/enterprise/messages, plus /api/tickets, /api/customers, /api/lines, /api/bills, /api/plans, /api/devices, /api/outages, /api/contact-center/cases. Use /api/search with the narrative's distinctive strings (org name, error text, ticket number) to find the starting record quickly. Then fetch the per-record endpoints you actually need: /api/enterprise/sla/{account_id}, /api/enterprise/accounts/{id}, /api/enterprise/incidents/{id}, /api/diagnostics/{ticket_id}, /api/troubleshooting/{ticket_id}.

Read the payload's own envelope: if a list endpoint returns a wrapper object with an items or data field, take the field name from what came back instead of assuming a bare array, and read field names from records rather than from the narrative.

## 4. Join on keys, never on resemblance
Resolve the narrative subject to exactly one record per entity along the foreign-key chain: account to incidents to export runs to messages to SLA terms; or ticket to customer to lines to bills to plan and device; or contact-center case to ticket. Rules that decide the join when it is not obvious:

- Prefer an exact id or code match. Names are ambiguous: when two accounts or customers normalize to the same name, disambiguate with a second recorded field (domain, contact email, account number quoted in the complaint, region, plan, incident date) and keep that discriminator in mind for the rest of the joins.
- Select the incident by the window and statuses the complaint implies, not by the first row returned: the incident whose recorded start and end contain the failure, whose affected service or component matches, and whose status is consistent with a completed response.
- Select the failed run set explicitly: filter export runs by the incident (or account) and by a status field indicating failure, inside the named window. Record how many runs matched and their ids before measuring anything; if the complaint speaks relatively (last night, since the upgrade), translate it into the run timestamps you actually see.
- Owners are people or teams named in an owner, assignee, assigned_to or contact field on the incident, the run or the messages; copy them with their role or title when the record carries one.

## 5. Derive the SLA credit from policy and measured window
This leaf is the one most often wrong, so do it as an explicit calculation.

1. Fetch /api/enterprise/sla/{account_id} and read every term: the credit schedule (rate or amount per downtime tier), the measurement rule (what counts as downtime, and from when to when), the base the credit applies to (monthly recurring charge, monthly fee, contract value), the unit and rounding, any cap, and any exclusion such as planned maintenance or customer-caused failure.
2. Measure the failed window from the records: start from the first failed run's start (or the incident's recorded impact start, when the SLA measures incident downtime), end from the last failed run's end or the recorded resolution timestamp. Convert to the unit the schedule uses (minutes or hours), keep the raw value, and round only once at the end.
3. Apply the schedule: find the tier that contains the measured duration, take its rate, and apply it to the recorded base, credit = rate x base, or the schedule's own formula when it is written differently (per-hour pro-rata, per-day of service). Respect the cap and the rounding unit. If the schedule is expressed in days or hours of service rather than money, emit that form.
4. Sanity-check the number: credit is zero or positive, does not exceed the cap or the base, the tier bounds really do contain the measured duration, and the base is the figure the SLA or bill record states — never the amount the customer demanded.
5. State the arithmetic in the credit note — tier, measured duration, base, rate, result — so the figure is traceable. Emit in the template's unit and form only.

## 6. Respect time
Emit windows as explicit start and end timestamps in the records' own format and offset, never as phrases such as about four hours. Use the fields the records provide (started_at, completed_at, failed_at, resolved_at, created_at, updated_at); do not synthesize a timestamp from a duration, and do not convert time zones unless the template demands a specific zone — then say which zone you used.

## 7. Write the artifacts the requirements enumerate
When the template asks for response artifacts (acknowledgement, cause summary, remediation, credit note, follow-up), fill each top-down from the established evidence, in short specific prose, reusing the concrete ids, dates, durations and figures already fixed:

- acknowledgement: names the account and ticket/case id and the window, and confirms the failure was verified in the records;
- cause summary: the recorded root cause (code plus description as recorded) on the affected service or component, with the recorded start;
- remediation: the fix or workaround recorded on the incident or run (status, action, resolution time), not a promise invented for the email;
- credit note: the policy tier, measured window, base and computed figure, and how it will be applied;
- follow-up: the named owner or team and the next recorded or required checkpoint.

Do not restate the complaint's wording, add apologies or filler; keep each prose leaf to one or two sentences.

## 8. Verify against the contract, then write
Re-read the template and walk every leaf of your object in template order: key present, correct parent, correct type, allowed enum, correct unit, non-empty. Then verify the evidence: every id exists in the fetched data with that spelling, every timestamp appears in a record, every figure recomputes from the stored inputs, and no key exists that the template does not name. Confirm the file parses as JSON and contains nothing outside the object, then write it to the required path as the only deliverable.

If a required value has no supporting record, emit the closest recorded fact in the same form (the incident's recorded cause string, the run's recorded error code, the account's recorded name) and keep the leaf's type. Treat a gap as a signal to check one more collection before answering, not as licence to invent.
