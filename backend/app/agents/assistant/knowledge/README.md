# Assistant knowledge

`example_disease.md` preserves the supplied archive's clinical records and
scenarios. At startup, the assistant reads selected fields from the matching
condition, along with the corresponding draft pathology file in
`scenario\knowledge` and `experience_and_examination.md`. It also reads
selected communication guidance from the assessor's
`knowledge\characteristics.md`. All source material is unreviewed background,
not patient facts or approved clinical guidance. The 36 source scenarios are
not used for session selection.
