checks:
- id: contract-read-first
  check: The answer template and the requirements file were read before any API call, and every required key path, type, unit and enum was written down.
- id: template-conformance
  check: The final object contains exactly the keys the template names (plus any it explicitly allows), with the right nesting, types and units, and parses as JSON with no surrounding prose.
- id: identifiers-verbatim
  check: Every id, code, name and timestamp in the answer was copied from an API record and still exists in the fetched data.
- id: entity-join-unambiguous
  check: Each narrative entity resolved to exactly one record through id or foreign-key fields, with a named discriminator where names were ambiguous.
- id: causes-from-records
  check: Root cause, status and severity come from recorded fields, not from the complainant's wording.
- id: sla-credit-computed
  check: The credit follows the SLA endpoint's terms applied to the measured failed window, in the unit the template requires.
- id: times-explicit
  check: Windows carry explicit start and end timestamps in the records' own format and time zone.
- id: artifacts-specific
  check: Each requested response artifact cites the concrete ids, dates and figures already established, with no filler and no restatement of the complaint.
- id: no-unsupported-values
  check: No value is invented; anything the data does not support was replaced by the closest recorded fact in the expected form.
- id: output-path
  check: The answer was written to the required file path as the only deliverable.
