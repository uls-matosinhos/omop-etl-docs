"""Build ETL documentation pages (markdown) from a lypto docs IR. No source code is emitted."""
import json, os, re, sys, textwrap, collections

ir_path, docs = sys.argv[1], sys.argv[2]
ir = json.load(open(ir_path))
CDM = "omop_cdm_ohdsi"
VOCAB = {"concept", "vocabulary", "concept_ancestor", "concept_relationship"}
ORDER = ["person", "observation_period", "death", "visit_occurrence", "visit_detail",
         "condition_occurrence", "procedure_occurrence", "drug_exposure", "measurement",
         "observation", "note", "episode", "episode_event", "cost", "care_site",
         "condition_era", "drug_era"]
GROUP = {"sgd": "SClínico Hospitalar (SGD)", "sinus": "SClínico Cuidados Primários (SINUS)",
         "sape": "SAPE (nursing)", "sgicm": "SGICM (hospital pharmacy)",
         "clinidata": "Clinidata (current laboratory)", "clinidata_sbe": "Clinidata (legacy laboratory)",
         "clinidatares": "Clinidata (current laboratory)", "enfin": "ENFIN", "infarmed": "INFARMED",
         "aux": "auxiliary reference tables", "acss": "ACSS-GDH reference"}

def clean_doc(d):
    d = textwrap.dedent("\n" + (d or "")).strip("\n")
    lines = d.splitlines()
    if len(lines) > 1:
        lines = [lines[0]] + textwrap.dedent("\n".join(lines[1:])).splitlines()
    out = []
    for ln in lines:
        if re.match(r"^\s*(Args|Arguments|Returns|Raises|Yields|Example|Examples):\s*$", ln):
            break
        out.append(ln)
    return "\n".join(out).strip()

def short(t):
    return t.split(".", 1)[1] if t.startswith(CDM + ".") else t

def src_list(j):
    tabs = []
    for s in (j.get("mapping") or {}).get("sources") or [{"table": t} for t in j["src_tables"]]:
        t = s["table"]
        if t.startswith(CDM + ".") and t.split(".")[-1] in VOCAB | {"source_to_concept_map"}:
            continue
        if t == j["dst_table"]:
            continue
        if t not in tabs:
            tabs.append(t)
    return tabs

def col_table(j):
    rows = (j.get("mapping") or {}).get("column_mappings") or []
    if not rows:
        return ""
    md = ["| CDM column | Source | Note |", "|---|---|---|"]
    for r in rows:
        src = f"`{short(r['src_table'])}.{r['src_col']}`" if r.get("src_col") else ""
        note = r.get("expression") or ""
        note = "constant / default" if note == "(constant)" else note
        md.append(f"| `{r['dst_col']}` | {src} | {note} |")
    return "\n".join(md)

jobs = [j for j in ir["jobs"] if j["dst_table"].startswith(CDM + ".")]
by_t = collections.defaultdict(list)
for j in jobs:
    by_t[j["dst_table"].split(".")[-1]].append(j)

os.makedirs(os.path.join(docs, "cdm"), exist_ok=True)
nav = []
clinical = [t for t in ORDER if t in by_t] + sorted(t for t in by_t if t not in ORDER and t not in VOCAB)
idx = ["# CDM tables", "",
       "One section per OMOP CDM table populated by the ETL. Each table lists the jobs that write",
       "into it, the source tables each job reads, and the column-level mapping traced from the ETL",
       "definition. Cleaning jobs (`del_*`) that remove rows from a table are listed with it.", "",
       "| CDM table | Jobs | Source systems |", "|---|---|---|"]
for t in clinical:
    js = by_t[t]
    systems = sorted({GROUP.get(s.split(".")[0], s.split(".")[0]) for j in js for s in src_list(j)
                      if not s.startswith(CDM + ".")})
    idx.append(f"| [{t}]({t}.md) | {len(js)} | {', '.join(systems) or 'derived from CDM tables'} |")
    p = [f"# {t.upper()}", ""]
    load = [j for j in js if not j["name"].startswith("del_")]
    dels = [j for j in js if j["name"].startswith("del_")]
    for j in load:
        p += [f"## `{j['name']}`", ""]
        srcs = src_list(j)
        if srcs:
            p += ["**Reads:** " + ", ".join(f"`{s}`" for s in srcs), ""]
        d = clean_doc(j.get("docstring")).split("\n\n")[0].replace("\n", " ").strip()
        if d:
            p += [d, ""]
        ct = col_table(j)
        if ct:
            p += ["**Column mapping**", "", ct, ""]
    if dels:
        p += ["## Cleaning", ""]
        for j in dels:
            d = clean_doc(j.get("docstring")).split("\n\n")[0].replace("\n", " ")
            p += [f"- `{j['name']}` — {d}" if d else f"- `{j['name']}`"]
        p += [""]
    open(os.path.join(docs, "cdm", f"{t}.md"), "w").write("\n".join(p))
    nav.append(t)
open(os.path.join(docs, "cdm", "index.md"), "w").write("\n".join(idx) + "\n")

# local vocabulary jobs: one summary page, no column detail
v = ["# Local vocabulary jobs", "",
     "Jobs that register the local codes of each source system as site concepts and vocabularies",
     "(see [Vocabularies](vocabularies.md)).", "", "| Job | Writes | Reads |", "|---|---|---|"]
for t in sorted(VOCAB):
    for j in sorted(by_t.get(t, []), key=lambda x: x["name"]):
        v.append(f"| `{j['name']}` | `{t}` | {', '.join(f'`{s}`' for s in src_list(j))} |")
open(os.path.join(docs, "vocabulary-jobs.md"), "w").write("\n".join(v) + "\n")
print("tables:", nav)
