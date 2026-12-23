entries:
- title: Multi-entity complaint resolved by joins
  pattern: >-
    A complaint names an organization, a date range and a failed operation. Fetch the catalog,
    list the account, incident, export-run and message collections, then follow foreign keys from
    the matched account to its incidents, from those incidents to the runs inside the named
    window, and from the runs to the messages that name owners. Answer with the account id,
    incident id, run window, recorded cause and the owner fields, each copied verbatim.
  why: The narrative supplies the search keys; the records supply every emitted value.
- title: SLA credit derived from policy, not from the request
  pattern: >-
    Read the SLA record for the matched account, take its credit terms and measurement rule,
    measure the failed window from the export-run timestamps, and compute the credit in the
    template's unit. Emit that figure, not the amount the customer demanded.
  why: A credit is a function of recorded policy and recorded downtime; either one alone is wrong.
- title: Strict template with nested artifacts
  pattern: >-
    When the template nests response artifacts, build the object top-down from the template,
    fill each leaf only after its evidence is fixed, then re-walk the template to check every
    leaf. Prose leaves stay short, specific and grounded in the ids and dates already used.
  why: Nested templates fail on shape rather than on knowledge; walking the template catches both.
