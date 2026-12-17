"""Check the conceptual model against the logical triage data model it was derived from.

Usage: python3 -I check_conceptual.py      exits 1 if a check fails. Standard library only.

Checks (fail):
- every logical entity belongs to exactly one concept or is the association entity of exactly one conceptual
  relationship, and nothing names an entity the logical model lacks; every concept a relationship names exists;
- 'realised' is direct, path or none: direct exactly when logical_relationships is filled, path exactly when path is
  filled, none when both are empty; association entities appear only on direct rows;
- every reference ("From verb To", as in triage-relationships.csv) resolves to exactly one logical relationship;
- a direct reference has one end in each of the row's two concepts (an association entity counts as either of its
  concepts), so a reference internal to one concept cannot stand for a crossing;
- a path is a chain: its first reference touches concept_from, its last touches concept_to, and each reference shares
  an entity with the next;
- every logical relationship whose two ends fall in different concepts is cited by some row, directly or on a path.

Findings (printed, not failures, because they are the point of the derivation): concepts with no logical entity, and
conceptual relationships with no logical home ('none') or only a path ('path').

Verification, not validation: it says the two levels are consistent, not that the concepts are the right ones."""
import csv
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def rows(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(cell):
    return [x.strip() for x in (cell or "").split(";") if x.strip()]


entities = {r["entity"] for r in rows("triage-data-model.csv")}
logical = {}
for r in rows("triage-relationships.csv"):
    key = f"{r['from_entity']} {r['relationship']} {r['to_entity']}"
    logical.setdefault(key, []).append(r)
concepts = rows("conceptual-model.csv")
crels = rows("conceptual-relationships.csv")
names = {c["concept"] for c in concepts}
fails = []

home = {}  # entity -> set of concepts it can stand for
placed = {}
for c in concepts:
    for e in split(c["logical_entities"]):
        placed.setdefault(e, []).append(f"concept {c['concept']}")
        home[e] = {c["concept"]}
for r in crels:
    for e in split(r["association_entities"]):
        placed.setdefault(e, []).append(f"association {r['concept_from']} {r['verb']} {r['concept_to']}")
        home[e] = {r["concept_from"], r["concept_to"]}
for e in sorted(entities):
    if len(placed.get(e, [])) != 1:
        fails.append(f"entity {e} is placed {len(placed.get(e, []))} times: {placed.get(e, [])}")
for e in sorted(set(placed) - entities):
    fails.append(f"{e} is not an entity of the logical model")


def resolve(label, ref):
    hits = logical.get(ref, [])
    if len(hits) != 1:
        fails.append(f"{label}: '{ref}' resolves to {len(hits)} logical relationships")
        return None
    return hits[0]["from_entity"], hits[0]["to_entity"]


used = set()
for r in crels:
    label = f"{r['concept_from']} {r['verb']} {r['concept_to']}"
    a, b = r["concept_from"], r["concept_to"]
    for side in (a, b):
        if side not in names:
            fails.append(f"{label}: unknown concept {side}")
    refs, path = split(r["logical_relationships"]), split(r["path"])
    want = {"direct": (True, False), "path": (False, True), "none": (False, False)}.get(r["realised"])
    if want is None:
        fails.append(f"{label}: realised must be direct, path or none")
    elif want != (bool(refs), bool(path)):
        fails.append(f"{label}: realised {r['realised']} with {len(refs)} logical relationships and "
                     f"{len(path)} path steps")
    if r["association_entities"] and r["realised"] != "direct":
        fails.append(f"{label}: association entities on a row that is not direct")
    for ref in refs:
        ends = resolve(label, ref)
        if not ends:
            continue
        used.add(ref)
        x, y = (home.get(e, set()) for e in ends)
        if not ((a in x and b in y) or (b in x and a in y)):
            fails.append(f"{label}: '{ref}' does not have one end in {a} and the other in {b} "
                         f"({ends[0]} in {sorted(x)}, {ends[1]} in {sorted(y)})")
    steps = []
    for ref in path:
        ends = resolve(label, ref)
        if ends:
            used.add(ref)
            steps.append(ends)
    if path and len(steps) == len(path):
        if not any(a in home.get(e, set()) for e in steps[0]):
            fails.append(f"{label}: path starts at {steps[0]}, which does not touch {a}")
        if not any(b in home.get(e, set()) for e in steps[-1]):
            fails.append(f"{label}: path ends at {steps[-1]}, which does not touch {b}")
        for s, t in zip(steps, steps[1:]):
            if not set(s) & set(t):
                fails.append(f"{label}: path breaks between {s} and {t}")

for key, hits in logical.items():
    x, y = (home.get(hits[0][k], set()) for k in ("from_entity", "to_entity"))
    if key not in used and x != y:
        fails.append(f"logical relationship crosses {sorted(x)} and {sorted(y)} but no conceptual relationship "
                     f"cites it: {key}")

print("Findings:")
for c in concepts:
    if not split(c["logical_entities"]):
        print(f"  concept with no logical entity: {c['concept']}")
for r in crels:
    if r["realised"] != "direct":
        print(f"  conceptual relationship realised {r['realised']}: {r['concept_from']} {r['verb']} {r['concept_to']}")

n_assoc = sum(len(split(r["association_entities"])) for r in crels)
print(f"Totals: {len(concepts)} concepts, {len(crels)} conceptual relationships "
      f"({sum(r['realised'] == 'direct' for r in crels)} direct, {sum(r['realised'] == 'path' for r in crels)} path, "
      f"{sum(r['realised'] == 'none' for r in crels)} none), {len(entities)} logical entities "
      f"({len(entities) - n_assoc} in concepts, {n_assoc} associations), {len(used)} of {len(logical)} logical "
      f"relationships cited")
for f in fails:
    print("FAIL:", f)
print("checks: all passed" if not fails else f"checks: {len(fails)} failed")
sys.exit(1 if fails else 0)
