**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, new free courses
published by an issuer, courses that were renamed or retired and new
language versions are welcome through
[GitHub Issues](https://github.com/LucasFerrazSEO/cursos-gratuitos-seo-marketing-digital/issues)
or a pull request.

## Inclusion criteria

A course enters the list only if all of this is true:

1. It is about **SEO, generative AI, analytics, ads, social media,
   content or digital marketing**.
2. It is published by the **company that owns the product or the
   platform** (Google, Microsoft, Meta, HubSpot, Semrush and similar) or
   by a **public body**. Courses by agencies, consultants and course
   marketplaces are not accepted.
3. The course is **free**, and the official page says so. A course whose
   content is free but whose exam is paid enters the list only for the
   course, with the exam noted, or goes to "Evaluated and left out".
4. Duration, certificate and validity can be read **on the issuer's own
   page**. What the page does not say is recorded as not stated.

## How to suggest a change

Open an issue or a pull request with:

- the course name and the issuer;
- the official link, in every language version you know of;
- what changed (price, duration, certificate, validity, retirement) and
  the official page that says so.

## Pull requests

1. Edit only `data/cursos.json`. The README tables and the CSVs are
   generated.
2. Use a new kebab-case `id` for a new course. Existing ids do not
   change.
3. Write every note in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the official page says. Do not fill gaps from third-party
  sites.
- Do not promise jobs, rankings or any other result from a certificate.
- No affiliate, agency or consultant links.
