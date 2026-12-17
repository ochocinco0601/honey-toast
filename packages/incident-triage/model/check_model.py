"""Check the shared triage data model and the walks against it, and print the totals the walk READMEs quote.

Usage: python -I check_model.py      exits 1 if a check fails. Standard library only.

Checks: every entity has a primary key; every foreign key resolves to a primary or alternate key, a single-column
one to a whole key and a composite one to every column of a primary or alternate key, from as many columns; the
logical file names no physical table, column, file or register id; each relationship joins two entities, and an
associative table its through names exists with those columns; each walk's mapping rows match found_by; every
walk reference resolves to a model row or relationship tagged with that walk; each walk row's where_it_lives and
status line up with its data_needed and agree with the mapping row and with every relationship row of the pair;
the latest walk's README quotes its verdicts, STAGE-3-CLOSE.md the model's totals and VIEWS-README.md the model
additions made with the stage 5 views, computed here; a name in
triage-superseded.csv is gone from the model and its new name present, and a walk's reference to it resolves to the
new name; Arrival's subtypes are the five listed in SUBTYPES, each kind a way in, each keyed by arrival_id alone (PK
and FK), with its Arrival relationship row and repeating no attribute of Arrival; Arrival.incident_id may be blank
for every kind; every name a derivation uses exists, and a derived attribute maps as derived or missing, never as a
value kept elsewhere; against the pinned model before the stage 3 close (BASELINE, the saved copy in baseline-pre-stage3-close/), STAGE-3-CLOSE.md
quotes the before totals, every mapping row then is here under its new name and unchanged unless the close's
corrections section names it, and a superseded relationship whose status changed is named in STAGE-3-CLOSE.md.
A walk README's model totals are the model as that walk left it.

This is verification (the files agree with each other and with the rules above), not validation: it cannot say
whether the model answers the questions a responder asks."""
import csv
import io
import pathlib
import re
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
WALKS = {"walk 01": "walk-01-monitor-component.csv", "walk 02": "walk-02-flow-health.csv",
         "walk 03": "walk-03-party-reports.csv", "walk 04": "walk-04-business-check.csv",
         "walk 05": "walk-05-dependency-notice.csv"}
LATEST = ("walk 05", "WALK-05-README.md")  # the latest walk, whose README quotes its verdicts
CURRENT = "STAGE-3-CLOSE.md"  # the document whose totals describe the current model
CLOSES = ["stage 3 close", "stage 5 views review", "tabletop 01"]  # model changes made outside a walk, each a found_by tag with its own mapping rows
VIEWS_README = "VIEWS-README.md"  # quotes the model additions made with the stage 5 views
STRICT = {"walk 03", "walk 04", "walk 05"}  # walks whose rows were generated from the mapping; earlier walks quote it by hand
SUBTYPES = {"Alert": "A monitor reports it", "HealthQuestion": "Someone asks for the health of a flow",
            "Report": "An affected party reports it", "BusinessCheck": "A business check finds mismatches after the fact",
            "DependencyNotice": "A supplier, partner or dependency gives notice"}  # Arrival's subtypes and their kinds
BASELINE = HERE / "baseline-pre-stage3-close"  # copy of the model before the stage 3 close
CORRECTIONS = "## Corrected after review"  # the section of CURRENT that names mapping rows changed since BASELINE
PHYSICAL = [r"\.cs\b", r"\bordering\.", r"\bcatalogdb\b", r"\bAvailableStock\b", r"\bOrder\.Id\b", r"\bx-requestid\b",
            r"\bOrderStatus\w*", r"\b[MLS]\d{2,3}\b", r"\bFM\d+\b", r"\bRM\d+\b",r"\bST\d\b", r"\beShop\b",
            r"\bAspire\b", r"\bRabbitMQ\b", r"\bpostgres\b"]


def rows(name):
    with open(HERE / name, newline="") as f:
        return list(csv.DictReader(f))


model, rels, maps = rows("triage-data-model.csv"), rows("triage-relationships.csv"), rows("triage-data-model-eshop.csv")
attrs = {f"{m['entity']}.{m['attribute']}": m for m in model}
entities = list(dict.fromkeys(m["entity"] for m in model))
fails = []


def keys(m):
    return [k.strip() for k in re.split(r";(?![^(]*\))", m["key"]) if k.strip()]


for e in entities:
    if not any("PK" in keys(m) for m in model if m["entity"] == e):
        fails.append(f"no PK: {e}")

def key_cols(entity, kind):
    return {f"{entity}.{m['attribute']}" for m in model if m["entity"] == entity and kind in keys(m)}


for k, m in attrs.items():
    for part in keys(m):
        if not part.startswith("FK ->"):
            continue
        tgt = part[len("FK ->"):].strip()
        comp = re.match(r"(\w+) \(([^)]*)\)", tgt)
        cols = [f"{comp[1]}.{c}" for c in comp[2].split("; ")] if comp else [tgt.split()[0].rstrip(",")]
        missing = [c for c in cols if c not in attrs]
        for c in missing:
            fails.append(f"FK target missing: {k} -> {c}")
        if missing:
            continue
        te = cols[0].split(".")[0]
        if comp:
            if set(cols) not in (key_cols(te, "PK"), key_cols(te, "AK")):
                fails.append(f"composite FK does not cover a whole PK or AK: {k} -> {tgt}")
            # source columns: every attribute of the entity carrying the same FK, plus any named by ", with E.a"
            sources = {x for x, a in attrs.items() if a["entity"] == m["entity"] and part in keys(a)}
            sources |= {x for x in re.findall(r"\b[A-Z]\w+\.\w+\b", tgt[comp.end():]) if x in attrs}
            if len(sources) != len(cols):
                fails.append(f"composite FK has {len(sources)} source columns for {len(cols)} target columns: {k} -> {tgt}")
        elif not ("AK" in keys(attrs[cols[0]]) or key_cols(te, "PK") == {cols[0]}):
            fails.append(f"FK target not a whole PK or an AK: {k} -> {cols[0]}")

for k, m in attrs.items():
    text = " ".join(m[c] for c in ("entity", "attribute", "meaning", "cardinality_note", "derivation"))
    for p in PHYSICAL:
        if re.search(p, text):
            fails.append(f"physical name in logical file: {k} matches {p}")

relkey = {}
for r in rels:
    relkey.setdefault(f"{r['from_entity']}>{r['to_entity']}", []).append(r)
for r in rels:
    pair = f"{r['from_entity']}>{r['to_entity']}"
    for end in (r["from_entity"], r["to_entity"]):
        if end not in entities:
            fails.append(f"relationship endpoint is not an entity: {pair} {end}")
    for x in re.findall(r"\b([A-Z]\w+)\.(\w+)\b", r["through"]):
        if ".".join(x) not in attrs:
            fails.append(f"relationship through names no attribute: {pair} {'.'.join(x)}")
    assoc = re.match(r"(\w+) \(([^)]*)\)", r["through"])
    if assoc and assoc[1] != "association":
        if assoc[1] not in entities:
            fails.append(f"relationship through names no associative table: {pair} {assoc[1]}")
        else:
            for c in assoc[2].split("; "):
                if f"{assoc[1]}.{c}" not in attrs:
                    fails.append(f"relationship through names no column: {pair} {assoc[1]}.{c}")

mapkey = {(r["entity_attribute"], r["scenario"]): r for r in maps}
for r in maps:
    if r["entity_attribute"] not in attrs:
        fails.append(f"mapping row for unknown attribute: {r['entity_attribute']}")
    elif r["found_by"] != attrs[r["entity_attribute"]]["found_by"]:
        fails.append(f"mapping found_by differs from model: {r['entity_attribute']} {r['scenario']}")
for w in [*WALKS, *CLOSES]:
    tagged = {k for k, m in attrs.items() if w in m["found_by"].split("; ")}
    mapped = {r["entity_attribute"] for r in maps if r["scenario"] == w}
    for k in sorted(tagged ^ mapped):
        fails.append(f"{w}: found_by and mapping rows disagree on {k}")

# superseded names: a walk keeps the names it used; each old name must be gone and its new name present
superseded = {r["old"]: r["new"] for r in rows("triage-superseded.csv")}
for old, new in superseded.items():
    if old in attrs or old in relkey:
        fails.append(f"superseded name still in the model: {old}")
    if new not in attrs and new not in relkey:
        fails.append(f"superseded name points to nothing: {old} -> {new}")

# Arrival subtypes, listed with their kinds: the entities keyed by an arrival's id are exactly these, each kind is a
# way in, Arrival.kind's constraint names each subtype, and its meaning names each way in that has no subtype
ways = {r["way_in"] for r in rows("ways_in.csv")}
found = {m["entity"] for m in model if "PK" in keys(m) and "FK -> Arrival.arrival_id" in keys(m)}
if found != set(SUBTYPES):
    fails.append(f"entities keyed by Arrival.arrival_id differ from the listed subtypes: {sorted(found ^ set(SUBTYPES))}")
for s, way in SUBTYPES.items():
    if way not in ways:
        fails.append(f"Arrival subtype's kind is not a way in: {s} {way}")
    if s not in attrs["Arrival.kind"]["cardinality_note"]:
        fails.append(f"Arrival.kind's constraint does not name subtype {s}")
for way in sorted(ways - set(SUBTYPES.values())):
    if way.lower() not in attrs["Arrival.kind"]["meaning"].lower():
        fails.append(f"Arrival.kind does not name a way in with no subtype: {way}")
subtypes = sorted(SUBTYPES)
arrival_attrs = {m["attribute"] for m in model if m["entity"] == "Arrival"} - {"arrival_id"}
for s in subtypes:
    if key_cols(s, "PK") != {f"{s}.arrival_id"} or "FK -> Arrival.arrival_id" not in keys(attrs[f"{s}.arrival_id"]):
        fails.append(f"Arrival subtype not keyed by arrival_id alone, as PK and FK: {s}")
    if not any(r["through"] == f"{s}.arrival_id" for r in relkey.get(f"Arrival>{s}", [])):
        fails.append(f"Arrival subtype has no relationship row from Arrival: {s}")
    for a in sorted(arrival_attrs & {m["attribute"] for m in model if m["entity"] == s}):
        fails.append(f"Arrival subtype repeats a supertype attribute: {s}.{a}")
for r in rels:
    if r["from_entity"] == "Arrival" and r["through"].endswith(".arrival_id") and r["to_entity"] not in subtypes:
        fails.append(f"relationship from Arrival to a non-subtype through arrival_id: {r['to_entity']}")

# an arrival of any kind may have no incident: an alert closed as an event at step 2 opens none
if not attrs["Arrival.incident_id"]["cardinality_note"].startswith("zero or one per arrival, for every kind"):
    fails.append("Arrival.incident_id is not zero or one per arrival for every kind")
for r in relkey.get("Arrival>Incident", []):
    if not r["cardinality"].startswith("many-to-zero-or-one") or "always" in r["cardinality"]:
        fails.append("Arrival>Incident requires an incident for some kind of arrival")

# a derivation names only attributes the model holds, and a derived attribute is never mapped as a value kept elsewhere:
# derived in eShop only if all its inputs are held there, otherwise missing
for k, m in attrs.items():
    for x in re.findall(r"\b[A-Z]\w+\.\w+\b", m["derivation"]):
        if x.split(".")[0] in entities and x not in attrs:
            fails.append(f"derivation names no attribute: {k} -> {x}")
    if m["kind"] == "derived":
        for r in maps:
            if r["entity_attribute"] == k and r["status"] not in ("derived", "derived (ambiguous)", "missing"):
                fails.append(f"derived attribute mapped as {r['status']}: {k} {r['scenario']}")

# carry-over against the pinned model before the stage 3 close: every mapping row then is here now under its new
# name, with the same where, status and value, unless CURRENT's corrections section names it; a superseded
# relationship whose status changed is named in CURRENT
def baseline(name):
    with open(BASELINE / name, newline="") as f:
        return list(csv.DictReader(f))


current_text = (HERE / CURRENT).read_text()
corrections = current_text.split(CORRECTIONS, 1)[1].split("\n## ", 1)[0] if CORRECTIONS in current_text else ""
old_model, old_rels, old_maps = (baseline(n) for n in ("triage-data-model.csv", "triage-relationships.csv", "triage-data-model-eshop.csv"))
for r in old_maps:
    name = superseded.get(r["entity_attribute"], r["entity_attribute"])
    now = mapkey.get((name, r["scenario"]))
    if not now:
        fails.append(f"mapping row lost since {BASELINE}: {r['entity_attribute']} {r['scenario']}")
    elif any(now[c] != r[c] for c in ("where_it_lives", "status", "eshop_value")) and f"`{name}`" not in corrections:
        fails.append(f"mapping row changed since {BASELINE} and not named in {CURRENT}'s corrections: {name} {r['scenario']}")
old_relstatus = {f"{r['from_entity']}>{r['to_entity']}": r["exists_in_register"].split(":")[0] for r in old_rels}
for old, new in superseded.items():
    if old in old_relstatus and any(x["exists_in_register"].split(":")[0] != old_relstatus[old] for x in relkey.get(new, [])):
        if f"`{old}`" not in current_text:
            fails.append(f"superseded relationship changed status and {CURRENT} does not name it: {old} -> {new}")
before = (f"Before: {len(dict.fromkeys(m['entity'] for m in old_model))} entities and {len(old_model)} attributes "
          f"({sum(m['kind'] == 'stored' for m in old_model)} stored, {sum(m['kind'] == 'derived' for m in old_model)} derived), "
          f"{len(old_rels)} relationships, {len(old_maps)} mapping rows.")
print("README:", before)
if before not in current_text:
    fails.append(f"{CURRENT} does not quote the computed baseline: {before}")

for w, f in WALKS.items():
    for r in rows(f):
        if r["data_needed"] == "-":
            continue
        data = [superseded.get(d, d) for d in r["data_needed"].split("; ")]
        where, status = r["where_it_lives"].split(" | "), r["status"].split("; ")
        if w in STRICT and not len(data) == len(where) == len(status):
            fails.append(f"{w} step {r['step']}: data_needed, where_it_lives and status do not line up")
            continue
        for i, d in enumerate(data):
            if ">" in d:
                rs = relkey.get(d)
                if not rs:
                    fails.append(f"{w} step {r['step']}: no relationship {d}")
                elif not any(w in x["found_by"] for x in rs):
                    fails.append(f"{w} step {r['step']}: relationship {d} not tagged {w}")
                elif w in STRICT and any((x["exists_in_register"].split(":")[0] or "blank") != status[i] for x in rs):
                    fails.append(f"{w} step {r['step']}: status of {d} differs from a relationship row")
            elif d not in attrs:
                fails.append(f"{w} step {r['step']}: no attribute {d}")
            elif w not in attrs[d]["found_by"]:
                fails.append(f"{w} step {r['step']}: {d} not tagged {w}")
            elif w in STRICT:
                mp = mapkey.get((d, w))
                if not mp or mp["where_it_lives"] != where[i] or mp["status"] != status[i]:
                    fails.append(f"{w} step {r['step']}: {d} differs from its mapping row")

# ---------------------------------------------------------------- totals
print(f"entities {len(entities)}; attributes {len(model)} "
      f"(stored {sum(m['kind'] == 'stored' for m in model)}, derived {sum(m['kind'] == 'derived' for m in model)})")
combo = Counter(tuple(sorted(x for x in m["found_by"].split("; ") if x)) for m in model)
TAG = {"stage 3 close": "s3", "stage 5 views review": "s5", "tabletop 01": "t01"}
print("attributes by walks:", "; ".join(f"{'+'.join(TAG.get(w, w[-2:]) for w in k)} {n}" for k, n in sorted(combo.items())))
print(f"relationships {len(rels)}:", dict(Counter(r["exists_in_register"].split(":")[0] or "blank" for r in rels)))
print(f"mapping rows {len(maps)}:", dict(Counter(r["scenario"] for r in maps)))
for w, f in WALKS.items():
    sub = [r for r in maps if r["scenario"] == w]
    used = {k for k, rs in relkey.items() if any(w in x["found_by"] for x in rs)}
    print(f"  {w}: {len(sub)} rows", dict(Counter(r["status"] for r in sub)),
          f"no eShop value {sum(r['eshop_value'] == '-' for r in sub)};",
          f"attributes tagged {sum(w in m['found_by'] for m in model)}; relationships tagged",
          sum(w in r["found_by"] for r in rels), f"({len(used)} distinct pairs);",
          "verdicts", dict(Counter(r["verdict"] for r in rows(f))))

# ---------------------------------------------------------------- README tallies, computed
SHORT = {"missing": "missing", "exists": "exists", "maintained elsewhere": "elsewhere", "blank in eShop": "blank",
         "derived": "derived", "derived (ambiguous)": "ambiguous", "exists (proposed)": "proposed"}


def tally(counter):
    order = list(SHORT)
    return ", ".join(f"{SHORT.get(k, k)} {n}" for k, n in
                     sorted(counter.items(), key=lambda kv: (-kv[1], order.index(kv[0]) if kv[0] in order else 99)))


w, readme = LATEST
v = Counter(r["verdict"] for r in rows(WALKS[w]))
close = [r for r in maps if r["scenario"] == CLOSES[0]]
views = [r for r in maps if r["scenario"] == CLOSES[1]]
expected = {
    readme: [f"Of {sum(n for k, n in v.items() if k != 'missing')} steps: **{v['holds']} hold, {v['partly']} partly, {v['breaks']} break**"],
    CURRENT: [
        f"**Totals:** {len(entities)} entities and {len(model)} attributes ({sum(m['kind'] == 'stored' for m in model)} stored, "
        f"{sum(m['kind'] == 'derived' for m in model)} derived). {len(rels)} relationships: "
        f"{tally(Counter(r['exists_in_register'].split(':')[0] or 'blank' for r in rels))}. {len(maps)} mapping rows. "
        f"The close's {len(close)}: {tally(Counter(r['status'] for r in close))}; "
        f"{sum(r['eshop_value'] == '-' for r in close)} without an eShop value.",
    ],
    VIEWS_README: [
        f"**Model additions:** new entities {sum(all(CLOSES[1] in m['found_by'] for m in model if m['entity'] == e) for e in entities)}, "
        f"new attributes {sum(CLOSES[1] in m['found_by'] for m in model)}, {sum(CLOSES[1] in r['found_by'] for r in rels)} "
        f"relationships, {len(views)} mapping rows: {tally(Counter(r['status'] for r in views))}.",
    ],
}
for doc, lines in expected.items():
    text = (HERE / doc).read_text()
    for line in lines:
        print("README:", line)
        if line not in text:
            fails.append(f"{doc} does not quote the computed tally: {line}")
for x in fails:
    print("FAIL", x)
print("checks:", "FAILED" if fails else "all passed")
sys.exit(1 if fails else 0)
