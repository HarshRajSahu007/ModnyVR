# Assessor knowledge

`characteristics.md` preserves the archive's personality, communication and
assessment data. At startup, the assessor reads proposed communication criteria
as background for its existing scoring categories. It does not import the
source's rubric or change the output schema. The assistant also reads selected
communication guidance from this file. The material and existing scores are
not validated; expert review is required.

`assessment_guidance.md` is the project-specific, transcript-only assessment
guide. The assessor includes it in its prompt; the assistant does not. It
defines evidence boundaries; the schema supports a null/not-assessed score.
`references.md` provides concise, prompt-ready summaries and stable links for
communication, educational assessment, feedback and UK optical-student
standards. The assessor cannot browse the web or retrieve full papers at
runtime. These sources provide background only, not validation of the rubric
or clinical guidance. The parent-folder assignment pack and architecture
report are design inputs, not clinical evidence.
