# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for note, link, duration or
validity fixes, minor for new courses or topics, major for changed ids,
topics or file formats.

## [1.1.0] - 2026-12-18

### Added

- A GEO and AI search topic with 8 courses: five new ones (Ahrefs Brand
  Radar, HubSpot Implementing AEO, The Open University introduction to
  GEO, Surfer AI Search Optimization Masterclass and Conductor Agentic
  AEO Academy) and three that were under generative AI (Ahrefs AEO,
  Semrush AI Visibility Essentials and HubSpot AEO Fundamentals).
- Five GEO courses evaluated and left out, with the reason.
- A FAQ entry on how few official GEO courses exist.

### Changed

- The topic "Generative AI and GEO" was split into "GEO and AI search"
  (`geo`) and "Generative AI" (`ai`).

## [1.0.0] - 2026-12-18

### Added

- 48 free official courses and certifications from 15 companies and
  Sebrae, in 7 topics (SEO, generative AI and GEO, analytics, ads, social
  media, content and digital marketing), each with the issuer, the
  official links in Portuguese, English and Spanish when they exist, the
  duration, the certificate or badge, its validity and a note in the
  three languages.
- A list of courses evaluated and left out (paid courses, paid exams,
  retired programs and courses without an official page), with the reason.
- `data/cursos.json` as the single source, `data/cursos.csv` and
  `data/deixados-de-fora.csv` generated from it, and `scripts/build.py`,
  which validates the data and writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
