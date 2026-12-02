---
id: identity_and_history
family: shared
title: Synthetic identity and general history pools
schema_version: "2.0"
version: 0.2.0
content_status: draft
reviewer: null
reviewer_role: null
review_date: null
change_note: "New. Fictional identity (name, date of birth, gender, optional address) and general health history the generator draws from."
sources: [S-ARCH, S-COM-GUIDE]
consumers: [generator]
---

# Synthetic identity and general history

Every patient is **fictional** [S-ARCH §1.2]. The generator combines a first
name and surname, a date of birth that matches the sampled age, and, if enabled,
an address in a made-up town. Nothing here describes a real person.

The general history pools give every patient a complete, plausible background,
so the student can practise asking about general health, medicines, allergies,
family history and lifestyle [S-COM-GUIDE p8; GOC stage 2 1.1.1, historical]. All
items are ordinary and non-sensitive on purpose. Weights are PSP.

<!-- data:identity -->
```yaml
gender_weights: {female: 0.49, male: 0.49, non_binary: 0.02}
pronouns: {female: she/her, male: he/him, non_binary: they/them}
first_names:
  female: [Amelia, Priya, Grace, Fatima, Chloe, Aisha, Hannah, Mei, Sophie, Zara, Olivia, Leah, Niamh, Ruth, Joy, Anika, Margaret, Helen, Ewa, Sarah]
  male: [Oliver, Arjun, James, Mohammed, Daniel, Kwame, Tom, Wei, Liam, Ravi, Samuel, Hassan, George, Ethan, Marek, David, Peter, Graham, Tunde, Rhys]
  non_binary: [Alex, Jordan, Sam, Robin, Jamie, Casey, Morgan, Charlie]
surnames: [Smith, Patel, Jones, Khan, Williams, Brown, Taylor, Ahmed, Wilson, Evans, Okafor, Nowak, Chen, Davies, Murphy, Singh, Hughes, Ali, Clarke, Walker, Mensah, O'Brien, Rossi, Kowalski, Begum, Thompson, Wright, Hussain, Edwards, Green]
include_address: true
address:
  streets: [Willow Lane, Maple Row, Elm Close, Orchard Way, Station Road, Kingfisher Drive, Brook Street, Hawthorn Avenue, Mill Lane, Church View]
  towns: [Brindlewick, Hollowmere, Fernleigh Cross, Oakhaven, Ashby Vale, Larkfield Green]   # invented town names
  note: "Synthetic address. No postcode is generated."
occupations:                                  # tags let a pathology raise the chance of some jobs
  - {job: teacher, tags: [indoor]}
  - {job: office administrator, tags: [indoor, screen]}
  - {job: software developer, tags: [indoor, screen]}
  - {job: retail assistant, tags: [indoor]}
  - {job: nurse, tags: [indoor]}
  - {job: delivery driver, tags: [driving, outdoor]}
  - {job: bus driver, tags: [driving]}
  - {job: builder, tags: [outdoor]}
  - {job: landscape gardener, tags: [outdoor]}
  - {job: farm worker, tags: [outdoor]}
  - {job: postal worker, tags: [outdoor]}
  - {job: groundskeeper, tags: [outdoor]}
  - {job: café owner, tags: [indoor]}
  - {job: accountant, tags: [indoor, screen]}
  - {job: hairdresser, tags: [indoor]}
  - {job: university student, tags: [indoor, screen]}
  - {job: retired, tags: [retired]}
retirement_age: 66                             # over this age, 'retired' becomes likely (PSP)
```

<!-- data:general_history -->
```yaml
medical_history:
  - {value: "no major health problems", weight: 0.55}
  - {value: "high blood pressure, controlled with a daily tablet", weight: 0.12, min_age: 40, medication: "one blood pressure tablet a day (can't remember the name)"}
  - {value: "type 2 diabetes, managed with tablets", weight: 0.07, min_age: 40, medication: "diabetes tablets twice a day"}
  - {value: "hay fever in the summer", weight: 0.10, medication: "antihistamine tablets in summer"}
  - {value: "asthma, mild", weight: 0.07, medication: "a blue inhaler when needed"}
  - {value: "underactive thyroid", weight: 0.04, min_age: 30, medication: "a thyroid tablet every morning"}
  - {value: "high cholesterol", weight: 0.05, min_age: 45, medication: "a statin at night"}
allergies:
  - {value: "no known allergies", weight: 0.80}
  - {value: "penicillin (gave a rash)", weight: 0.08}
  - {value: "pollen (hay fever)", weight: 0.07}
  - {value: "sticking plasters", weight: 0.05}
family_eye_history:
  - {value: "no eye conditions in the family that they know of", weight: 0.70}
  - {value: "mother had cataracts in her seventies", weight: 0.12}
  - {value: "father has glaucoma", weight: 0.08}
  - {value: "not sure; doesn't know much about family health", weight: 0.10}
ocular_history:
  - {value: "no eye problems apart from needing glasses", weight: 0.50}
  - {value: "never needed glasses", weight: 0.20, max_age: 45}
  - {value: "wears reading glasses", weight: 0.25, min_age: 42}
  - {value: "wears glasses for distance and reading", weight: 0.15, min_age: 45}
last_eye_test:
  - {value: "about two years ago", weight: 0.45}
  - {value: "about a year ago", weight: 0.25}
  - {value: "can't remember, a few years ago", weight: 0.25}
  - {value: "never had a full eye examination", weight: 0.05}
smoking:
  - {value: "doesn't smoke", weight: 0.75}
  - {value: "used to smoke, stopped years ago", weight: 0.13}
  - {value: "smokes about ten a day", weight: 0.12}
driving:
  - {value: "drives most days", weight: 0.60}
  - {value: "doesn't drive", weight: 0.40}
screen_use:
  - {value: "uses a computer or phone for several hours a day", weight: 0.60}
  - {value: "doesn't use screens much", weight: 0.40}
general_concerns_by_anxiety:                   # the anxiety axis sets how strongly worry is voiced
  low: "not especially worried; mainly wants it sorted"
  medium: "would like to know if it's anything to worry about"
  high: "very worried it might be serious or affect their sight"
```
