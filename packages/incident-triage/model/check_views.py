"""Check the external views against the method, the walks and the logical model.

Usage: python -I check_views.py      exits 1 if a check fails. Standard library only.

Checks:
- the five view files are what build_views.py's build() produces now (no hand edits, no stale build);
- every step in parts.csv and draft-part2.csv has a row in view-steps.csv, and no other step does; each step's
  view_ids name views in views.csv and agree with those views' steps_served; V0, the running record, serves every step;
- every fed_by and face attribute exists in triage-data-model.csv, and every face attribute is in its view's fed_by;
- reach: every attribute a step uses (its used_by_steps; "every step" means all of them) is in the fed_by of a view
  of that step, and so is every attribute a walk row names in data_needed for that step;
- records: every attribute a step writes is stored, is in the fed_by of a view of that step, and is on that view's
  face marked recorded_here; views.csv's records names it;
- shows: each phrase names attributes in its view's fed_by, or gives a reason; shows_unfed lists exactly the
  phrases with none;
- ways in: every way in in ways_in.csv has one row in view-ways-in.csv, its opens_on and moves_to views serve step 0,
  its arrival entity exists (or it says it has none), and a way with a walk names a walk that exists;
- tiers: a link is a reference (a foreign key or an identifier); gap kinds are the three named ones.
Also reports, without failing, the attributes a view's shows phrase promises but that view draws at no step (a link is
not drawn), and the attributes (links aside) a step uses that are on no face of its views for any way in (a
step's attribute should be on a face or one click away), and the face sizes per view, step and way in.

This is verification, not validation: it cannot say whether a responder can do the step on the view. The competency
walks in VIEWS-README.md are the validation."""
import csv
import importlib.util
import pathlib
import sys
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True  # leave no __pycache__ beside the package files
spec = importlib.util.spec_from_file_location("build_views", HERE / "build_views.py")
bv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bv)
GAP_KINDS = set(bv.GAP_KINDS)


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


split = bv.split


def main():
    fails = []
    for name, (header, rows) in bv.build().items():
        on_disk = (HERE / name).read_bytes().decode("utf-8") if (HERE / name).exists() else ""
        if on_disk.replace("\r\n", "\n") != bv.render(header, rows).replace("\r\n", "\n"):
            fails.append(f"{name} differs from what build_views.py builds now: run python -I build_views.py")

    steps = [r["step"] for r in read("parts.csv") + read("draft-part2.csv")]
    model = {f"{r['entity']}.{r['attribute']}": r for r in read("triage-data-model.csv")}
    entities = {r["entity"] for r in model.values()}
    views = {r["view_id"]: r for r in read("views.csv")}
    vsteps = {r["step_id"]: r for r in read("view-steps.csv")}
    fields = read("view-fields.csv")
    fed = {v: set(split(r["fed_by"])) for v, r in views.items()}

    for s in steps:
        if s not in vsteps:
            fails.append(f"step {s} has no row in view-steps.csv")
    for s in vsteps:
        if s not in steps:
            fails.append(f"view-steps.csv names step {s}, which the method does not have")
    for s, r in vsteps.items():
        for v in split(r["view_ids"]):
            if v not in views:
                fails.append(f"step {s} names view {v}, not in views.csv")
            elif s not in split(views[v]["steps_served"]):
                fails.append(f"step {s} names {v}, whose steps_served omits it")
    for vid, v in views.items():
        for s in split(v["steps_served"]):
            if s not in vsteps or vid not in split(vsteps[s]["view_ids"]):
                fails.append(f"{vid} serves step {s}, but view-steps.csv does not name {vid} for it")
        for a in fed[vid] | set(split(v["face"])):
            if a not in model:
                fails.append(f"{vid}: {a} is not in triage-data-model.csv")
        for a in split(v["face"]):
            if a not in fed[vid]:
                fails.append(f"{vid}: face attribute {a} is not in its fed_by")
    if "V0" not in views or set(split(views["V0"]["steps_served"])) != set(steps):
        fails.append("V0, the running record, does not serve every step")

    def views_of(s):
        return split(vsteps[s]["view_ids"]) if s in vsteps else []

    # reach: the model's used_by_steps, then the walks' data_needed
    for a, r in model.items():
        used = steps if r["used_by_steps"].startswith("every step") else [s for s in split(r["used_by_steps"]) if s in steps]
        for s in used:
            if not any(a in fed[v] for v in views_of(s)):
                fails.append(f"step {s} uses {a}, which no view of step {s} reaches")
    need = bv.walk_needs()
    for (w, s), attrs in sorted(need.items()):
        for a in sorted(attrs):
            if s in steps and not any(a in fed[v] for v in views_of(s)):
                fails.append(f"{w} step {s} names {a}, which no view of step {s} reaches")

    # records
    face_rec = {(r["view_id"], r["step_id"], r["attribute"]) for r in fields if r["tier"] == "face" and r["recorded_here"]}
    for s, r in vsteps.items():
        for a in split(r["writes"]):
            if a not in model:
                fails.append(f"step {s} writes {a}, not in the model")
                continue
            if model[a]["kind"] != "stored":
                fails.append(f"step {s} writes {a}, which is {model[a]['kind']}, not stored")
            holders = [v for v in views_of(s) if (v, s, a) in face_rec]
            if not holders:
                fails.append(f"step {s} writes {a}, which is on the face of no view of the step")
            for v in holders:
                if a not in fed[v] or a not in views[v]["records"]:
                    fails.append(f"{v} records {a} at step {s} but its fed_by or records column omits it")

    # shows
    shows = read("view-shows.csv")
    for r in shows:
        attrs = split(r["fed_by"])
        if not attrs and not r["unfed_reason"]:
            fails.append(f"{r['view_id']} shows '{r['phrase']}' with no attribute and no reason")
        for a in attrs:
            if a not in fed.get(r["view_id"], set()):
                fails.append(f"{r['view_id']} shows '{r['phrase']}' fed by {a}, not in its fed_by")
    for vid, v in views.items():
        unfed = [r["phrase"] for r in shows if r["view_id"] == vid and not split(r["fed_by"])]
        if split(v["shows_unfed"]) != unfed:
            fails.append(f"{vid} shows_unfed does not list exactly its unfed phrases")

    # ways in
    ways = {r["way_in"]: r for r in read("view-ways-in.csv")}
    for r in read("ways_in.csv"):
        w = ways.get(r["way_in"])
        if not w:
            fails.append(f"way in '{r['way_in']}' opens on no view")
            continue
        for v in split(w["opens_on"]) + split(w["moves_to"]):
            if v not in views or "0" not in split(views[v]["steps_served"]):
                fails.append(f"way in '{r['way_in']}' opens on {v}, which does not serve step 0")
        held = w["arrival_held_as"]
        if held not in entities and not held.startswith("Arrival only"):
            fails.append(f"way in '{r['way_in']}' is held as {held}, not an entity")
        if not w["walk"].startswith("none") and w["walk"] not in bv.WALKS:
            fails.append(f"way in '{r['way_in']}' names walk {w['walk']}, which does not exist")
    for w in ways:
        if w not in {r["way_in"] for r in read("ways_in.csv")}:
            fails.append(f"view-ways-in.csv names '{w}', which is not a way in")

    # tiers and gap kinds
    for r in fields:
        if r["tier"] == "link" and not bv.is_link(model[r["attribute"]]):
            fails.append(f"{r['view_id']} step {r['step_id']}: {r['attribute']} is a link but no reference")
        for k in split(r["gap_kind"]):
            if k.replace(" (some walks)", "") not in GAP_KINDS:
                fails.append(f"{r['view_id']}: unknown gap kind {k}")

    # report: used at a step, on no face of its views (rule 4)
    on_face = {(r["step_id"], r["attribute"]) for r in fields if r["tier"] == "face"}
    noface = sorted({f"{a} ({s})" for a, r in model.items() for s in split(r["used_by_steps"])
                     if s in steps and (s, a) not in on_face and not bv.is_link(r)})
    sizes = Counter()
    for r in fields:
        if r["tier"] != "face":
            continue
        for w in bv.WALKS:
            if w in r["ways_in"] or r["ways_in"].startswith(("all", "every")):
                sizes[(r["view_id"], r["step_id"], w)] += 1

    shown = set().union(*fed.values())
    print(f"{len(steps)} steps, {len(views)} views, {len(shown)} of {len(model)} attributes reachable from a view")
    print("Not on any view: " + "; ".join(sorted(set(model) - shown)))
    print("face / fed_by per view: " + "; ".join(f"{v} {len(split(r['face']))}/{len(fed[v])}" for v, r in views.items()))
    print(f"face per view, step and way in: largest {max(sizes.values())}, median {sorted(sizes.values())[len(sizes) // 2]}")
    print(f"Used at a step, not a link, but on no face of its views for any walked way in ({len(noface)}): "
          + "; ".join(noface))
    # report: an attribute a view's shows phrase promises that renders on that view at no step, on the face or one
    # click away (a link is not drawn). Not a failure: identifiers named in a phrase (a case's key, a move's id) are
    # shown through the rows they key, and five such phrases exist; a failing check would need each judged first.
    rendered = {(r["view_id"], r["attribute"]) for r in fields if r["tier"] in ("face", "one click")}
    unshown = sorted({f"{r['view_id']} {a}" for r in shows for a in split(r["fed_by"]) if (r["view_id"], a) not in rendered})
    print(f"Promised by a shows phrase but drawn nowhere on its view ({len(unshown)}): " + "; ".join(unshown))
    for f in fails:
        print("FAIL: " + f)
    print("OK" if not fails else f"{len(fails)} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
