"""Build and validate the list of free official SEO, GEO, analytics and
digital marketing courses.

Reads data/cursos.json (the only source of truth) and:

- validates every course and every excluded item (unique id, required
  fields, allowed values, at least one official link, notes in three
  languages);
- writes data/cursos.csv (one row per course) and
  data/deixados-de-fora.csv (one row per course left out);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "cursos.json"
COURSES_CSV = ROOT / "data" / "cursos.csv"
EXCLUDED_CSV = ROOT / "data" / "deixados-de-fora.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")
VERSIONS = (("pt", "PT"), ("en", "EN"), ("es", "ES"))

CERTIFICATE = {
    "certificate": {"en": "Certificate", "pt": "Certificado", "es": "Certificado"},
    "certificate-after-exam": {
        "en": "Certificate after an exam",
        "pt": "Certificado após prova",
        "es": "Certificado tras un examen",
    },
    "badge": {"en": "Digital badge", "pt": "Selo digital (badge)", "es": "Insignia digital"},
    "none": {"en": "No certificate", "pt": "Sem certificado", "es": "Sin certificado"},
    "unknown": {"en": "Not stated", "pt": "Não informado", "es": "No indicado"},
}
LEVELS = ("beginner", "intermediate", "advanced", None)
NOT_STATED = {"en": "Not stated", "pt": "Não informada", "es": "No indicada"}
NEVER = {"en": "Does not expire", "pt": "Não expira", "es": "No caduca"}
MONTHS = {"en": "{n} months", "pt": "{n} meses", "es": "{n} meses"}
REQUIRED = ("id", "issuer", "name", "topic", "level", "urls", "languages", "duration",
            "certificate", "validity", "exam", "note", "source", "checked")

HEAD = {
    "courses": {
        "en": "| Course | Issuer | Versions | Duration | Certificate | Validity | Note |",
        "pt": "| Curso | Emissor | Versões | Carga horária | Certificado | Validade | Observação |",
        "es": "| Curso | Emisor | Versiones | Duración | Certificado | Validez | Nota |",
    },
    "excluded": {
        "en": "| Course | Issuer | Why it is left out |",
        "pt": "| Curso | Emissor | Por que ficou de fora |",
        "es": "| Curso | Emisor | Por qué quedó fuera |",
    },
    "topics": {
        "en": "| Topic | Courses | With a PT version | With an ES version | With a certificate or badge |",
        "pt": "| Tema | Cursos | Com versão em PT | Com versão em ES | Com certificado ou selo |",
        "es": "| Tema | Cursos | Con versión en PT | Con versión en ES | Con certificado o insignia |",
    },
    "total": {"en": "Total", "pt": "Total", "es": "Total"},
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict | None) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: expected texts in {', '.join(LANGS)}")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def slug(text: str) -> str:
    """Anchor GitHub generates for a heading."""
    return re.sub(r"[^\w\- ]", "", text.lower()).replace(" ", "-")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    topics = data["topics"]
    for key, label in topics.items():
        check_text(f"topic {key}", label)
    seen: set[str] = set()
    for c in data["courses"]:
        cid = c.get("id", "?")
        for key in REQUIRED:
            if key not in c:
                fail(f"{cid}: missing field {key}")
        if cid in seen:
            fail(f"duplicate id {cid}")
        seen.add(cid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", cid):
            fail(f"{cid}: id must be kebab-case")
        for key in ("issuer", "name"):
            if "|" in c[key]:
                fail(f"{cid}: {key} contains a pipe")
        if c["topic"] not in topics:
            fail(f"{cid}: topic {c['topic']!r} not declared")
        if c["level"] not in LEVELS:
            fail(f"{cid}: level {c['level']!r} not in {LEVELS}")
        if set(c["urls"]) != set(LANGS):
            fail(f"{cid}: urls must have the keys {', '.join(LANGS)}")
        if not any(c["urls"].values()):
            fail(f"{cid}: at least one official url is required")
        for lang, url in c["urls"].items():
            if url and not url.startswith("https://"):
                fail(f"{cid}: url {lang} must start with https://")
        if c["languages"] is not None and not isinstance(c["languages"], list):
            fail(f"{cid}: languages must be a list or null")
        if c["duration"] is not None:
            check_text(f"{cid} duration", c["duration"])
        if c["certificate"] not in CERTIFICATE:
            fail(f"{cid}: certificate {c['certificate']!r} not in {sorted(CERTIFICATE)}")
        v = c["validity"]
        if not (v is None or v == "never" or (isinstance(v, int) and v > 0)):
            fail(f"{cid}: validity must be null, 'never' or a number of months")
        if c["exam"] not in (True, False, None):
            fail(f"{cid}: exam must be true, false or null")
        check_text(f"{cid} note", c["note"])
        if not c["source"] or not all(s.startswith("https://") for s in c["source"]):
            fail(f"{cid}: source must be a list of https urls")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c["checked"]):
            fail(f"{cid}: checked must be YYYY-MM-DD")
    for e in data["excluded"]:
        for key in ("name", "issuer"):
            if "|" in e[key]:
                fail(f"excluded {e['name']}: {key} contains a pipe")
        check_text(f"excluded {e['name']}", e["reason"])
        if not e.get("source", "").startswith("https://"):
            fail(f"excluded {e['name']}: source must be an https url")
    return data


def duration(c: dict, lang: str) -> str:
    return c["duration"][lang] if c["duration"] else NOT_STATED[lang]


def validity(c: dict, lang: str) -> str:
    if c["certificate"] in ("none", "unknown"):
        return "-"
    v = c["validity"]
    if v is None:
        return NOT_STATED[lang]
    if v == "never":
        return NEVER[lang]
    return MONTHS[lang].format(n=v)


def build_courses_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "issuer", "name", "topic", "level", "url_pt", "url_en", "url_es",
                "languages", "duration_en", "duration_pt", "duration_es", "certificate",
                "validity_months", "exam", "note_pt", "note_en", "note_es", "source", "checked"])
    for c in data["courses"]:
        d = c["duration"] or {}
        w.writerow([c["id"], c["issuer"], c["name"], c["topic"], c["level"] or "",
                    c["urls"]["pt"] or "", c["urls"]["en"] or "", c["urls"]["es"] or "",
                    " ; ".join(c["languages"] or []), d.get("en", ""), d.get("pt", ""), d.get("es", ""),
                    c["certificate"], "" if c["validity"] is None else c["validity"],
                    "" if c["exam"] is None else str(c["exam"]).lower(),
                    c["note"]["pt"], c["note"]["en"], c["note"]["es"],
                    " ; ".join(c["source"]), c["checked"]])
    return buf.getvalue()


def build_excluded_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["name", "issuer", "reason_pt", "reason_en", "reason_es", "source"])
    for e in data["excluded"]:
        w.writerow([e["name"], e["issuer"], e["reason"]["pt"], e["reason"]["en"], e["reason"]["es"],
                    e["source"]])
    return buf.getvalue()


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    topics = data["topics"]
    courses = data["courses"]

    lines = [HEAD["topics"][lang], "|---|---|---|---|---|"]
    tot = [0, 0, 0, 0]
    for key, label in topics.items():
        cs = [c for c in courses if c["topic"] == key]
        row = [len(cs), sum(1 for c in cs if c["urls"]["pt"]), sum(1 for c in cs if c["urls"]["es"]),
               sum(1 for c in cs if c["certificate"] not in ("none", "unknown"))]
        tot = [a + b for a, b in zip(tot, row)]
        lines.append(f"| [{label[lang]}](#{slug(label[lang])}) | " + " | ".join(map(str, row)) + " |")
    lines.append(f"| **{HEAD['total'][lang]}** | " + " | ".join(f"**{n}**" for n in tot) + " |")
    out["topics"] = "\n".join(lines)

    parts: list[str] = []
    for key, label in topics.items():
        cs = [c for c in courses if c["topic"] == key]
        if not cs:
            continue
        parts += [f"### {label[lang]}", "", HEAD["courses"][lang], "|---|---|---|---|---|---|---|"]
        for c in cs:
            main = c["urls"][lang] or c["urls"]["en"] or next(u for u in c["urls"].values() if u)
            versions = " · ".join(f"[{tag}]({c['urls'][code]})" for code, tag in VERSIONS if c["urls"][code])
            parts.append(f"| [{c['name']}]({main}) | {c['issuer']} | {versions} | {duration(c, lang)} | "
                         f"{CERTIFICATE[c['certificate']][lang]} | {validity(c, lang)} | {c['note'][lang]} |")
        parts.append("")
    out["courses"] = "\n".join(parts).rstrip("\n")

    lines = [HEAD["excluded"][lang], "|---|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| [{e['name']}]({e['source']}) | {e['issuer']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {COURSES_CSV: build_courses_csv(data), EXCLUDED_CSV: build_excluded_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    issuers = len({c["issuer"] for c in data["courses"]})
    print(f"ok: {len(data['courses'])} courses, {issuers} issuers, {len(data['excluded'])} excluded"
          + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
