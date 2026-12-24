# Reflexion buffer

## Trial 1 (2026-12-14T10:20:08Z)
- Treat the answer template as the contract: enumerate every key and nested object it declares, fill each one, and confirm no extra narrative or missing branch remains before writing the final JSON.
- Read the task's payload attachments before querying anything; they define identifiers, reporting dates, definitions, and allowed value shapes that constrain what counts as a correct answer.
- Pull the full linked record set for the target entity through the available endpoints — case, member/plan context, request lines, policy criteria, documents, event history, and status records — and reconcile them so each field derives from the source record that owns it.
- Apply the stated as-of date as a hard filter: include only documents and events current and relevant for the determination, and explicitly record which documents are excluded and why.
- Compute derived values (deadlines, intervals, repricing, per-line and queue aggregates) from the retrieved dates and amounts, round currency to cents, preserve source ordering, and emit null for genuinely absent modifiers rather than dropping fields.
- Validate the finished object by re-reading the template key by key against your output, reparsing it as JSON, and querying again for any field whose supporting record you could not locate.
