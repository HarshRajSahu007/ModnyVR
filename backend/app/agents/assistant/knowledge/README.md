# Assistant knowledge

`example_disease.md` preserves the supplied archive's clinical records and
scenarios. At startup, the assistant reads the `conditions` JSON section and
uses only selected fields from the record matching the assigned case. It also
reads selected communication guidance from the assessor's
`knowledge\characteristics.md`. All source material is unreviewed background,
not patient facts or approved clinical guidance. The 36 source scenarios are
not used for session selection.
