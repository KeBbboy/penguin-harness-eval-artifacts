Solve the task directly from its statement. These tasks are evidence-retrieval jobs: a payload narrative makes several claims, the console API holds the authoritative records, and a strict JSON template fixes the shape of the answer. Work in this order.

1. Fix the contract first. Read the answer template and the requirements file before touching the API. Write out every required key path, its type, its nesting and any enum or unit the template or requirements impose. Note whether additional keys are permitted and whether prose fields carry length or tone constraints. The final answer is that object and nothing else: no commentary, no keys the template does not name unless it explicitly allows them.

2. Turn the narrative into questions. From the complaint and prompt, list the identifiers they mention (organization names, account or ticket numbers, dates, error strings, plan names) and the claims they make (an outage happened, an export failed, a credit is owed, someone is responsible). Each claim becomes one field of the answer, supported by a record rather than by the narrative.

3. Read the catalog, then the collections. Start from GET /api/catalog to learn which collections exist and what their fields are called, then fetch whole collections instead of guessing ids. The console is small, so listing /api/enterprise/accounts, /incidents, /export-runs, /messages, /tickets, /customers, /lines, /bills, /plans, /devices, /outages and /api/contact-center/cases is cheaper than probing. Follow with the per-record endpoints you actually need, such as /api/enterprise/sla/{account_id}, /api/diagnostics/{ticket_id} and /api/troubleshooting/{ticket_id}.

4. Join on keys, not on resemblance. Resolve the narrative subject to exactly one record per entity through id fields and foreign keys (account -> incidents -> export runs -> messages -> SLA terms). Prefer an exact id or code match over a similar-sounding name; when two candidates remain, use a second field (date, status, contact) to disambiguate and name the discriminator to yourself. Copy ids, names, statuses and timestamps verbatim from the records; never retype them from memory, and never paraphrase a value the template expects as an identifier.

5. Derive only what the data and policy support. A root cause is the cause recorded on the incident, not the customer's hypothesis. An SLA credit is the policy from the SLA endpoint applied to the measured failed window (duration and affected scope), with the arithmetic done in the unit the template asks for. An owner is a person or team named in an owner or assignee field. If a required value has no supporting record, report the closest recorded fact rather than inventing one, keeping the field in the template's expected form.

6. Respect time. Put timestamps in the format the records use (ISO 8601 where present) and express windows as the explicit start and end that the export run or incident records, not as a rounded phrase. Time zones come from the record, not from assumption.

7. Write the artifacts the requirements enumerate. When the template asks for response artifacts (acknowledgement, cause summary, remediation, credit note, follow-up), fill each with the concrete ids, dates and figures already established, in short specific prose. Do not restate the complaint; state what the records show and what will happen next.

8. Verify against the contract before answering. Re-read the template, walk every required key in your object, and confirm type, enum, unit and nesting; confirm every id you emit exists in the data you fetched and every figure is traceable to a record or a stated policy formula. Then write the JSON file.

Keep the output the task asks for: the JSON object at the required path, valid and parseable.
