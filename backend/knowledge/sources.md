---
id: sources
family: governance
title: Source register
schema_version: "2.0"
version: 0.3.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "Clarify the limits of source attribution and verification."
---

# Source register

The IDs below identify sources cited by the library; citations do not establish
that each statement or simulation parameter has been verified against a source.
Page numbers are the PDF page numbers of the supplied files. Web references were
listed in the supplied clinical reference; they were not re-checked for this draft.

**Evidence labels** (from the clinical reference, used on every item):

| Label | Meaning |
|---|---|
| ECE | Established clinical evidence (guideline, published scale or study) |
| DI | Derived interpretation of published evidence |
| PSP | Proposed ModnyVR simulation parameter (an engineering choice) |
| IE | Insufficient evidence for a reliable number |
| CVR | Clinical validation required before production use |

## Project documents

| ID | Document | What it gives us |
|---|---|---|
| S-BP | *Blepharitis and Pterygium.docx* (ModnyVR, 2 pages + 4 images) | Original condition notes: anterior blepharitis subtypes, risk %, symptoms, exam, treatment; pterygium description, 3 grades, OSDI-by-grade table (Table 4), exam, surgery. |
| S-CR | *ModnyVR – Blepharitis and Pterygium: Clinical, Visual and Severity Implementation Reference* (24 pp; PDF, DOCX and MD versions are the same text) | Grading scales, five-level simulation mapping, sign/symptom matrices, Unreal parameters, visual prompts, patient lines, history, differentials, UK management, validation checklist. Cited as `S-CR §x.y`. |
| S-ARCH | *ModnyVR Proposed Clinical Knowledge Architecture* (report .docx + .drawio) | Three source families (A, B, C), symptom entry fields, provenance metadata, generator, pre-session compiler, access matrix, acceptance tests. |
| S-HACK | *ModnyVR Hackathon Introduction* (9 slides) | Three AI roles, Challenge A, demonstration criteria for 8 December. |
| S-PERS | *Virtual Patient Personality Space.xlsx* (via `clinical_knowledge_v0.3`, archived in `archive/characteristics.md`) | Anxiety and cooperation levels and examples; developed descriptions. |
| S-REFHACK | *Ref_Hackathon.docx* (archived) | Reference list for the original six sources and five personality papers. |

## Communication Skills Development Portfolio (College of Optometrists and King's College London)

| ID | Document | Pages |
|---|---|---|
| S-COM-INTRO | *Comms skills in optometry – Introduction and background.pdf* | 20 |
| S-COM-GUIDE | *Comms skills in optometry – Guide to communication.pdf* (14 topics) | 32 |
| S-COM-SKILLS | *Comms skills in optometry – Skills development section.pdf* | 61 |

Notes: the portfolio describes video research on more than 60 consultations in nine
practices (S-COM-INTRO p5) and a scoping exercise (72 practitioner questionnaires,
20 student questionnaires, interviews and a patient focus group; p9). Its GOC
competency numbers are historical; check current GOC requirements before quoting them.

## Web sources cited by the clinical reference (S-CR footnotes)

| ID | Source | S-CR footnotes |
|---|---|---|
| R-HOSSEINI-2018 | Hosseini K et al. Development and evaluation of a measure of patient-reported symptoms of blepharitis. *Health Qual Life Outcomes* 2018. https://link.springer.com/article/10.1186/s12955-018-0839-5 | 1, 14, 17, 20, 21, 31, 48 |
| R-EFRON | Efron grading scales, CooperVision. https://coopervision.com/node/188176 | 2 |
| R-DEMODEX-TRIAL | Treatment of Demodex blepharitis: randomized controlled trial of lotilaner 0.25% (collarette and erythema grading). https://www.tandfonline.com/doi/full/10.1080/09273948.2022.2093755 | 3, 15 |
| R-MGD-PPP | Evaporative dry eye due to meibomian gland dysfunction: preferred practice pattern guidelines. https://pmc.ncbi.nlm.nih.gov/articles/PMC10276722/ | 4, 22, 23, 49 |
| R-TFOS-DEWS2 | TFOS DEWS II diagnostic methodology. https://www.tfosdewsreport.org/report-diagnostic_methodology/131_36/en/ | 5 |
| R-PTERYGIUM-VASC | Vascular characteristics and haemodynamics of severe and mild pterygium. https://pmc.ncbi.nlm.nih.gov/articles/PMC12573568/ | 6, 34, 40 |
| R-COO-BLEPH | College of Optometrists Clinical Management Guideline: Blepharitis (lid margin disease). https://www.college-optometrists.org/clinical-guidance/clinical-management-guidelines/blepharitis_lidmargindisease | 7, 13, 50 |
| R-AAO-PPP | AAO Blepharitis Preferred Practice Pattern (2024). https://www.aaojournal.org/article/S0161-6420(24)00008-3/fulltext | 8, 9, 12, 25, 30, 32 |
| R-DEMODEX-PREV | Prevalence of Demodex blepharitis in US eye care clinic patients (collarettes). https://pmc.ncbi.nlm.nih.gov/articles/PMC9017705/ | 10, 18 |
| R-MGD-PREV | Global prevalence of meibomian gland dysfunction: systematic review and meta-analysis. https://pubmed.ncbi.nlm.nih.gov/32589483/ | 11 |
| R-LID-VASC | Eyelid margin vascularity in MGD diagnosis and management. https://pmc.ncbi.nlm.nih.gov/articles/PMC12574964/ | 16 |
| R-EFRON-CL | Efron grading scales for contact lens complications (PDF). https://static1.squarespace.com/static/5d0073d7931319000102aebf/t/65c4320a0f37d21bf5d7cc61/1707356684024/Efron%2BGrading%2BScales%2Bfor%2BContact%2BLens%2BComplications.pdf | 19, 24 |
| R-AAO-SUMMARY | AAO Blepharitis guideline summary 2024 (Guideline Central). https://www.guidelinecentral.com/guideline/10664/ | 26, 27 |
| R-NHS-BLEPH | NHS: Blepharitis. https://www.nhs.uk/conditions/Blepharitis/ | 28 |
| R-MOORFIELDS-BLEPH | Moorfields Eye Hospital: blepharitis (health professionals). https://www.moorfields.nhs.uk/for-health-professionals/common-eye-condition-management/blepharitis | 29 |
| R-COO-PTERYGIUM | College of Optometrists Clinical Management Guideline: Pterygium. https://www.college-optometrists.org/clinical-guidance/clinical-management-guidelines/pterygium | 33, 37, 42 |
| R-PTERYGIUM-META-2018 | Prevalence and risk factors of pterygium: systematic review and meta-analysis. https://pubmed.ncbi.nlm.nih.gov/29551597/ | 35 |
| R-PTERYGIUM-GLOBAL-2023 | Global, regional and national prevalence of pterygium in 2023: systematic review and modelling. https://pubmed.ncbi.nlm.nih.gov/42466630/ | 36 |
| R-STATPEARLS-PTERYGIUM | StatPearls: Pterygium. https://www.ncbi.nlm.nih.gov/books/NBK558907/ | 38, 39, 41, 47 |
| R-PTERYGIUM-REVIEW | Understanding and managing pterygium. https://pmc.ncbi.nlm.nih.gov/articles/PMC5340105/ | 43 |
| R-EYEWIKI-PTERYGIUM | EyeWiki: Pterygium. https://eyewiki.aao.org/Pterygium | 44 |
| R-GSTT-PTERYGIUM | Guy's and St Thomas' NHS FT: having surgery for a pterygium. https://www.guysandstthomas.nhs.uk/health-information/pterygium/having-surgery-pterygium | 45 |
| R-COCHRANE-PTERYGIUM | Conjunctival autograft versus amniotic membrane transplantation for pterygium: findings from a Cochrane review. https://pubmed.ncbi.nlm.nih.gov/28734814/ | 46 |
| R-BJO-2023 | Pterygium measurement figure (LengthP, WidthP, AreaP; 0–2, 2–4, >4 mm). https://bjo.bmj.com/content/early/2023/02/28/bjo-2022-322552 | visual reference P1 |
| R-MDPI-2022 | Multi-image pterygium severity examples. https://www.mdpi.com/2075-4418/12/3/639 | visual reference P2 |

## Personality references listed in S-BP / S-REFHACK

| ID | Reference |
|---|---|
| R001 | ScienceDirect article S2352250X25001095 (2025). https://www.sciencedirect.com/science/article/pii/S2352250X25001095 |
| R002 | iResearchNet: Psychology of symptom perception and reporting. |
| R003 | ScienceInsights: How patient personality shapes health and treatment. |
| R004 | Van Helvoort D et al. Traits and distorted symptom presentation: a scoping review. *Psychological Injury and Law* 2022;15:151–171. https://doi.org/10.1007/s12207-022-09446-0 |
| R005 | *Current Psychology* (Springer). https://doi.org/10.1007/s12144-021-02240-2 |

These five were listed in the source document but not summarised there; this library
does not rely on them for any specific rule.
