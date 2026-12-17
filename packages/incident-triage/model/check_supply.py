"""Check supply-map.csv against the triage data model, the eShop walks and the views, and print its counts.

Usage: python3 -I check_supply.py      exits 1 if a check fails. Standard library only.

Checks:
- every model field (entity.attribute in triage-data-model.csv) appears exactly once and no other field does;
- kind, when, system_of_record, before_tabletop and stalls_production take values from the fixed lists;
- eshop_now is the worst status over every walk in triage-data-model-eshop.csv, and eshop_by_walk lists each walk's
  status (worst first: missing, not emitted, blank; then proposed, maintained elsewhere, derived; exists best);
- every Entity.attribute a method names exists in the model, and a derived row names at least one input;
- derived rule: a derived field's before_tabletop is the worst of its inputs' (map from eShop, then scenario author
  writes, then none);
- both directions of the tabletop rule, over the fields a view needs: the fields on a view's face, plus the fields
  they depend on (the keys of their rows, the records their links point to and, for a design or reference record
  pointed to, its other fields a view shows). A needed design or reference field that eShop lacks (absent, or kept
  only in a system eShop does not have) must not be `none` unless its note says why ("tabletop none: ...");
  a field that is not needed, or is runtime or recorded, must be `none`;
- a production stall is a needed field that eShop lacks.

Prints the counts by kind and eShop status, by before_tabletop, and the production stalls.

This is verification (the file agrees with the model, the walks and its own rules), not validation: whether the
supply methods would work is for the tabletop and for production to show."""
import csv
import pathlib
import re
import sys
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
KINDS = ["design", "reference", "runtime", "recorded", "derived"]
WHENS = ["before any incident", "continuously", "at the incident"]
SOR_PREFIXES = ["flow register", "service catalog or CMDB", "party registers", "incident tool", "change records",
                "telemetry: ", "the case's own system", "the responder via the views", "derived"]
BEFORE = ["map from eShop", "scenario author writes", "none"]  # worst first
RANK = {"missing": 0, "not emitted (FM79)": 0, "blank in eShop": 0, "exists (proposed)": 1,
        "maintained elsewhere": 2, "derived": 3, "exists": 4}
TIE = ["missing", "not emitted (FM79)", "blank in eShop"]
SHORT = {"missing": "missing", "not emitted (FM79)": "not emitted", "blank in eShop": "blank",
         "exists (proposed)": "proposed", "maintained elsewhere": "elsewhere", "derived": "derived",
         "exists": "exists"}
ABSENT = {"missing", "blank in eShop", "not emitted (FM79)"}
NAME = re.compile(r"\b([A-Z][A-Za-z]+\.[a-z_]+)\b")
FK = re.compile(r"FK -> ([A-Z]\w+)(?:\.(\w+)| \(([^)]*)\))")


def read(name):
    with open(HERE / name, newline="") as fh:
        return list(csv.DictReader(fh))


def walk_label(scenario):
    m = re.fullmatch(r"walk (\d+)", scenario)
    if m:
        return "w" + m.group(1)
    m = re.fullmatch(r"stage (\d+) (\w+).*", scenario)
    return f"s{m.group(1)}-{m.group(2)}" if m else scenario


def eshop_status():
    """field -> (worst status, compact per-walk list)."""
    per = defaultdict(list)
    for r in read("triage-data-model-eshop.csv"):
        per[r["entity_attribute"]].append((r["scenario"], r["status"]))
    out = {}
    for f, rows in per.items():
        worst = min(rows, key=lambda x: (RANK[x[1]], TIE.index(x[1]) if x[1] in TIE else 0))[1]
        groups = defaultdict(list)
        for sc, st in rows:
            groups[st].append(walk_label(sc))
        order = sorted(groups, key=lambda st: (RANK[st], TIE.index(st) if st in TIE else 0))
        out[f] = (worst, "; ".join(SHORT[st] + ": " + " ".join(groups[st]) for st in order))
    return out


def needed_fields(model, kind_of):
    """Fields on a view's face, plus the fields those depend on."""
    face = {r["attribute"] for r in read("view-fields.csv") if r["tier"] == "face"}
    shown = {r["attribute"] for r in read("view-fields.csv")}
    by_entity = defaultdict(list)
    for r in model:
        by_entity[r["entity"]].append(r)
    need = set(face)
    for r in model:
        f = r["entity"] + "." + r["attribute"]
        if f not in face:
            continue
        for x in by_entity[r["entity"]]:
            if "PK" in x["key"]:
                need.add(r["entity"] + "." + x["attribute"])
        for m in FK.finditer(r["key"]):
            ent = m.group(1)
            targets = [m.group(2)] if m.group(2) else [a.strip() for a in m.group(3).split(";")]
            need.update(ent + "." + a for a in targets)
            if kind_of.get(ent + "." + targets[0]) in ("design", "reference"):
                need.update(ent + "." + x["attribute"] for x in by_entity[ent]
                            if ent + "." + x["attribute"] in shown)
    return face, need


def inputs_of(row, known):
    return [n for n in NAME.findall(row["method"]) if n in known and n != row["field"]]


def main():
    errors = []
    model = read("triage-data-model.csv")
    known = {r["entity"] + "." + r["attribute"] for r in model}
    eshop = eshop_status()
    rows = read("supply-map.csv")
    by_field = {r["field"]: r for r in rows}
    kind_of = {r["field"]: r["kind"] for r in rows}
    face, need = needed_fields(model, kind_of)

    seen = Counter(r["field"] for r in rows)
    for f, n in seen.items():
        if n > 1:
            errors.append(f"{f}: appears {n} times")
        if f not in known:
            errors.append(f"{f}: not a model field")
    for f in known - set(seen):
        errors.append(f"{f}: model field missing from the supply map")

    for r in rows:
        f, kind, bt = r["field"], r["kind"], r["before_tabletop"]
        if kind not in KINDS:
            errors.append(f"{f}: kind '{kind}' not one of {KINDS}")
        if r["when"] not in WHENS:
            errors.append(f"{f}: when '{r['when']}' not one of {WHENS}")
        if not any(r["system_of_record"].startswith(p) for p in SOR_PREFIXES):
            errors.append(f"{f}: system_of_record '{r['system_of_record']}' not from the fixed list")
        if (kind == "derived") != (r["system_of_record"] == "derived"):
            errors.append(f"{f}: kind derived and system of record derived must go together")
        if bt not in BEFORE:
            errors.append(f"{f}: before_tabletop '{bt}' not one of {BEFORE}")
        if r["stalls_production"] not in ("yes", "no"):
            errors.append(f"{f}: stalls_production '{r['stalls_production']}' not yes or no")
        if f in eshop:
            worst, walks = eshop[f]
            if r["eshop_now"] != worst:
                errors.append(f"{f}: eshop_now '{r['eshop_now']}' but the worst over the walks is '{worst}'")
            if r["eshop_by_walk"] != walks:
                errors.append(f"{f}: eshop_by_walk '{r['eshop_by_walk']}' but the walks give '{walks}'")
        for n in NAME.findall(r["method"]):
            if n not in known:
                errors.append(f"{f}: method names {n}, which is not a model field")
        lacks = r["eshop_now"] in ABSENT or r["eshop_now"] == "maintained elsewhere"

        if kind == "derived":
            ins = inputs_of(r, known)
            if not ins:
                errors.append(f"{f}: derived, but its method names no field it is computed from")
            else:
                worst_in = min((by_field[i]["before_tabletop"] for i in ins), key=BEFORE.index)
                if bt != worst_in:
                    errors.append(f"{f}: derived, before_tabletop '{bt}' but the worst of its inputs is '{worst_in}'")
        elif kind in ("runtime", "recorded"):
            if bt != "none":
                errors.append(f"{f}: a {kind} field is injected or typed during play; before_tabletop must be none")
        elif f not in need:
            if bt != "none":
                errors.append(f"{f}: no view needs it, so before_tabletop must be none")
        elif lacks and bt == "none" and "tabletop none:" not in r["note"]:
            errors.append(f"{f}: a view needs it and eShop lacks it ({r['eshop_now']}), but before_tabletop is none "
                          "with no 'tabletop none:' reason in the note")
        elif not lacks and bt != "none":
            errors.append(f"{f}: eShop holds it ({r['eshop_now']}), so before_tabletop must be none")

        if r["stalls_production"] == "yes" and (f not in need or r["eshop_now"] not in ABSENT):
            errors.append(f"{f}: stalls_production yes, but it is not both needed by a view and absent in eShop")

    statuses = sorted({r["eshop_now"] for r in rows}, key=lambda s: -RANK[s])
    by = Counter((r["kind"], r["eshop_now"]) for r in rows)
    width = max(len(s) for s in statuses)
    print(f"{len(rows)} fields ({len(face)} on a view's face, {len(need)} needed by a view)")
    print("kind".ljust(10) + "".join(s.rjust(width + 2) for s in statuses) + "total".rjust(8))
    for k in KINDS:
        print(k.ljust(10) + "".join(str(by[(k, s)]).rjust(width + 2) for s in statuses)
              + str(sum(by[(k, s)] for s in statuses)).rjust(8))
    print("total".ljust(10) + "".join(str(sum(by[(k, s)] for k in KINDS)).rjust(width + 2) for s in statuses)
          + str(len(rows)).rjust(8))
    print("\nbefore the tabletop:")
    for b in BEFORE:
        group = [r for r in rows if r["before_tabletop"] == b]
        print(f"  {b}: {len(group)}")
        if b != "none":
            for r in group:
                print(f"    {r['field']} ({r['kind']}, {r['eshop_now']})")
    print(f"\nstalls production: {sum(r['stalls_production'] == 'yes' for r in rows)}")

    if errors:
        print("\nFAILED:", file=sys.stderr)
        for e in errors:
            print("  " + e, file=sys.stderr)
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
