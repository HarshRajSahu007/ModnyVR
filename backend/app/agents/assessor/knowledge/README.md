# Assessor knowledge

`characteristics.md` preserves the archive's personality, communication and
assessment data. At startup, the assessor reads proposed communication criteria
as background for its existing scoring categories. It does not import the
source's rubric or change the output schema. The assistant also reads selected
communication guidance from this file. The material and existing scores are
not validated; expert review is required.

`assessment_guidance.md` is the project-specific, transcript-only assessment
guide. The assessor includes it in its prompt; the assistant does not. It
defines evidence boundaries and names the current schema's lack of a
not-assessed score state. Its research and professional references provide
background only, not validation of the rubric. The parent-folder assignment
pack and architecture report are design inputs, not clinical evidence.
