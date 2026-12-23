entries:
- title: Account to incident to runs to messages to SLA
  pattern: >-
    A complaint names an enterprise client and a failed nightly export. Read the catalogue, then
    the accounts collection, and fix the client to one account id, disambiguating on domain, account
    number or region when the name is shared. Follow account_id into incidents and pick the incident
    whose recorded window holds the failure and whose affected service matches; follow incident_id
    and the window into export-runs to fix the failed run ids; follow incident and run ids into
    messages to read owner and assignee fields. Emit the account id, incident id, run ids and
    window, the recorded cause code and description, and the owners verbatim.
  why: The narrative supplies only search keys; the foreign-key chain supplies every emitted value.
- title: Credit as rate applied to a recorded base
  pattern: >-
    Read the SLA record for the matched account and extract the tier table, the measurement rule,
    the base amount, the unit, the rounding and the cap. Measure the failed window from the runs'
    own start and end fields, find the tier that contains that duration, and compute the credit as
    the tier rate applied to the recorded base, rounded once at the end to the template's unit and
    capped. Emit the figure in the credit leaf and state tier, duration, base and rate in the
    credit note.
  why: A credit is policy applied to measured downtime; the amount the customer demands is not evidence.
- title: Ambiguous name, explicit discriminator
  pattern: >-
    When two accounts or customers normalize to the same name, choose the one whose recorded fields
    match a second independent key from the complaint (account number, contact domain, region, plan,
    incident date) and hold that key steady through every later join. If both still fit, prefer the
    record that actually owns the incident and run set the complaint describes, and note why.
  why: A wrong-subject join yields a plausible answer that fails on identifiers rather than on prose.
- title: Window fixed before anything is measured
  pattern: >-
    Turn relative phrases in the complaint (overnight, since the upgrade, for most of Tuesday) into
    explicit run timestamps first. If the failed runs are not contiguous, report the span the SLA
    measures, say which runs bound it, and keep the individual ids in the evidence table.
  why: Duration, tier and credit all depend on the window being fixed from records before computation.
- title: Nested artifacts built top-down
  pattern: >-
    Build the object from the template's own nesting, fill each leaf only after its evidence is
    fixed, then walk the template again in order checking presence, parent, type, unit and enum.
    Prose leaves stay one or two sentences and reuse the ids, dates and figures already emitted.
  why: Nested templates fail on shape more often than on knowledge; walking the template catches both.
