"""Write views-page.html: the method's external views, filled in with each eShop walk's values, for a phone.

Run from this folder: python3 -I build_views_page.py
Reads views.csv, view-fields.csv, view-layouts.csv, view-forms.csv, view-steps.csv, view-ways-in.csv, parts.csv, draft-part2.csv, walk-0N-*.csv,
triage-data-model.csv and triage-data-model-eshop.csv, and the eShop register for the names of its codes.
Every value on the page comes from those files.

Tabletops (TABLETOPS below) are further choices beside the walks. A tabletop's values come only from its package
(../tabletop/<folder>/): arrival-fields.csv (always), world-facts.csv and prep-filled.csv as world-fact-scope.csv lets
each be shown given what is in play, and the run's play log, play-log-run<N>.csv (step, field, value, source, invented),
whose rows up to a triage step are what the responder recorded and was handed by then. Each run has its own play log, so
a new run starts clean (FINDINGS.md finding 19); a run is a further entry in TABLETOPS. A code the play log names (S07, CHG-4471, ST2, P02, a role)
puts that thing in play. Each triage step's page shows play as it stood at that step; everything else reads "not known".
To show a later step: append its rows to the run's play log and rebuild.
A tabletop page also carries the supervisor report: per triage step reached, the responder's conclusion, evidence, how
sure, what is not known and the decision points it raised, read from its running-record entries and the readings it
was handed (finding 10). V7 carries a check of every element the impact statement standard asks for (finding 15).

Before writing, it checks the output and exits 1 without writing if:
- a register code is left bare, with no name after it (every code is rendered as kind, code, name);
- a code has no name in the register (or, for Q-C and Q-F, no gloss in the walk files);
- a walk's page shows a value that is not that walk's own (a review or close row gives a status, never a value);
- view-layouts.csv does not place every face field of a view in exactly one section, places a field that is not on
  the view's face, or names a form that view-forms.csv does not have;
- a view or a drawing labels a thing with a term that has no entry in GLOSSARY.md;
- a numbered step is left without its sense ("triage step" or "flow step"), or a method part is called a bare "part N".
"""
import csv
import glob
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "views-page.html")
def find_register():
    """The eShop register: the stage kit's worked example, read only for the names of its codes. The environment
    variable ESHOP_REGISTER, if set, names its folder; otherwise it is .claude/skills/bfo-stage-kit/example-eshop under
    the nearest folder above this one that holds it (the repository root)."""
    if os.environ.get("ESHOP_REGISTER"):
        return os.path.abspath(os.environ["ESHOP_REGISTER"])
    d = HERE
    while True:
        cand = os.path.join(d, ".claude", "skills", "bfo-stage-kit", "example-eshop")
        if os.path.isdir(cand) or os.path.dirname(d) == d:
            return cand
        d = os.path.dirname(d)


def find_glossary():
    """GLOSSARY.md: the first one found under the package root (the folder above model/)."""
    root = os.path.dirname(HERE)
    for d, dirs, files in os.walk(root):
        dirs.sort()
        if "GLOSSARY.md" in files:
            return os.path.join(d, "GLOSSARY.md")
    return os.path.join(root, "GLOSSARY.md")


REG = find_register()
GLOSSARY = find_glossary()

# The method's three parts, each ending at one of the incident's milestones: harm confirmed and assessed, fault
# located, harm stopped.
METHOD_PARTS = {"1": "Is it harm, and how much?", "2": "Where is the fault?", "3": "Stop the harm"}
V0_DECIDES = "where the incident stands, and what earlier triage steps already settled"

GAP_OF_STATUS = {
    "missing": "eShop doesn't keep this",
    "not emitted (FM79)": "eShop doesn't keep this",
    "blank in eShop": "eShop has a place for it, left empty",
    "exists (proposed)": "proposed, no source in eShop",
    "maintained elsewhere": "kept outside eShop",
}
NOT_MAPPED = "no mapping row for this walk"
EMPTY_VALUES = {"", "-"}

CODE_PAT = r"(?:Q-[CF]\d+|FM\d+|RM\d+|ST\d+|F\d+|L\d+|M\d+[A-Z]?|S\d+|R\d+|C\d+|e\d+)"
CODE_RE = re.compile(r"(?<![\w])(" + CODE_PAT + r")(?![\w])")
BARE_RE = re.compile(r"\b" + CODE_PAT + r"\b")
RANGE_RE = re.compile(r"(?<![\w])((?:FM|RM|ST|F|L|M|S|R|C|e)\d+)-((?:FM|RM|ST|F|L|M|S|R|C|e)\d+)(?![\w])")
OPEN, SEP, CLOSE = "\u27e6", "\u241f", "\u27e7"
TOKEN_RE = re.compile(OPEN + "[^" + CLOSE + "]*" + CLOSE)

ENTITY_KIND = {
    "Component": ("Component", "S"), "Subject": ("Component", "S"), "Stage": ("Stage", "ST"), "Flow": ("Flow", "F"),
    "Move": ("Move", "L"), "Measure": ("Measure", "M"), "Expectation": ("Expectation", "e"),
    "FailureMode": ("Failure mode", "FM"), "Remedy": ("Remedy", "RM"), "Capability": ("Capability", "C"),
    "ComponentCall": ("Link", "R"), "Step": ("Flow step", "step"),
    "CI": ("Configuration item", None), "ComponentFlow": ("Component on the flow", None),
    "CaseEvent": ("Case event", None), "MoveHop": ("Move's hop", None), "MoveComponent": ("Move's component", None),
    "ImpactStatement": ("Impact statement", None), "IncidentRole": ("Incident role", None),
    "IncidentEntry": ("Incident entry", None), "IncidentCase": ("Harmed case", None),
    "IncidentCaseFinding": ("Harmed case finding", None), "IncidentProblem": ("Incident's problem", None),
    "HealthQuestion": ("Health question", None), "BusinessCheck": ("Business check", None),
    "CheckFinding": ("Check finding", None), "OutcomeTerm": ("Outcome term", None), "CaseLine": ("Case line", None),
    "OutcomeComparison": ("Outcome comparison", None), "DependencyNotice": ("Dependency notice", None),
    "NoticeComponent": ("Notice's component", None), "SubscriptionPost": ("Subscription post", None),
    "MeasureObservation": ("Measure reading", None), "SeverityScheme": ("Severity scheme", None),
    "KnownError": ("Known error", None), "OperationStep": ("Operation's step", None),
    "IncidentChange": ("Suspected change", None), "ComponentParty": ("Who performs the component", None),
}
FIELD_LABEL = {
    "id": "Which ones", "fault_locus": "Where the fault is", "ci_id": "Configuration item", "code_ref": "Place in the code",
    "figure_basis": "What the figure rests on", "if_not": "If the move doesn't happen", "is_third_party": "Run by a third party?",
    "visible_to_customer": "Can the customer see it?", "id_in_telemetry": "Id in telemetry", "watched": "Watched?",
    "needs_approval": "Needs approval?", "hop_id": "Hop", "case_key": "Case key", "kept_for": "Kept for",
    "way_in": "How it came in", "opened_by": "What opened it", "says": "What it says", "by": "Who", "at": "When",
    "status_after": "Status after", "method_step": "Triage step", "serves_flows": "Flows it serves", "harm_as_of": "Harm as of",
    "owner_party_id": "Owner", "on_call_party_id": "On call", "party_id": "Party", "remedy_id": "Remedy",
    # these replaced the text fields IncidentRole.who and Case.who, labelled "Who" (triage-superseded.csv)
    "IncidentRole.party_id": "Who", "Case.party_id": "Who",
    # FailureMode.expected holds what the test shows when the mode is NOT the cause; .seen, when it is (triage-data-model.csv).
    "FailureMode.expected": "If not the cause, the test shows", "FailureMode.seen": "If the cause, the test shows",
}

# Which glossary term defines each kind the page labels. Entities come from conceptual-model.csv (logical_entities);
# the flow's own entities, and the association entities the conceptual model does not list, are named here.
ENTITY_TERM = {
    "Flow": "Flow", "Stage": "Stage", "Step": "Flow step", "Move": "Move", "State": "State", "Subject": "Component",
    "ComponentFlow": "Component", "MoveHop": "Hop", "MoveComponent": "Component", "NoticeComponent": "Component",
    "OperationStep": "Component", "IncidentCase": "Business case", "IncidentCaseFinding": "Business case",
    "IncidentProblem": "Problem", "SubscriptionPost": "Hop", "OutcomeComparison": "Expectation",
    "ImpactStatement": "Impact assessment / impact statement", "Priority": "Priority", "SeverityScheme": "Priority",
    "KnownError": "Known error", "IncidentChange": "Change", "ComponentParty": "Component",
}
CONCEPT_TERM = {"Event and alert": "Alert", "Fault location": "Fault localization", "Mitigation": "Mitigation", "Service": "Service"}
# Labels the drawings and the page itself carry.
FIXED_TERMS = ["Triage step", "Method part", "Standing check", "Walk", "Way in", "Flow", "Stage", "Flow step", "Component"]


def read(name, folder=HERE):
    with open(os.path.join(folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def walk_of(label):
    return label.strip().replace("walk ", "")


def short(text, cut=(": ",), cap=70):
    t = text.strip()
    if t.startswith("proposed: "):
        t = t[len("proposed: "):]
    for c in cut:
        if c in t:
            t = t.split(c)[0]
    if len(t) > cap:
        t = t[:cap].rsplit(" ", 1)[0] + "\u2026"
    return t[:1].upper() + t[1:]


def code_key(code):
    m = re.fullmatch(r"(Q-[CF]|FM|RM|ST|F|L|M|S|R|C|e)(\d+)([A-Z]?)", code)
    return (m.group(1), int(m.group(2)), m.group(3))


def load_register(walk_questions):
    names = {}

    def put(code, kind, name):
        if code and name:
            names[code_key(code)] = (kind, name)

    for r in read("flows.csv", REG):
        put(r["flow_id"], "Flow", short(r["name"]))
    for r in read("stages.csv", REG):
        put(r["stage"], "Stage", short(r["name"]))
    for r in read("lifecycle.csv", REG):
        put(r["move_id"], "Move", short(r["move"]))
    for r in read("measures.csv", REG):
        put(r["handle"], "Measure", short(r["measure"], cut=()))
    for r in read("expectations.csv", REG):
        put(r["expectation_id"], "Expectation", short(r["expectation"], cut=(), cap=60))
    for r in read("failure-modes.csv", REG):
        put(r["mode_id"], "Failure mode", short(r["mode"], cut=()))
    for r in read("remedies.csv", REG):
        put(r["remedy"], "Remedy", short(r["action"], cut=(": ", ". ", " ("), cap=60))
    for r in read("capabilities.csv", REG):
        put(r["capability_id"], "Capability", short(r["name"], cut=()))
    subj = read("subjects.csv", REG)
    part_name = {r["subject_id"]: r["name"] for r in subj if r["name"]}
    for r in subj:
        if r["kind"] == "relationship":
            a, b = part_name.get(r["from_id"]), part_name.get(r["to_id"])
            if a and b:
                put(r["subject_id"], "Link", a + " to " + b)
        else:
            put(r["subject_id"], "Component", r["name"])
    gloss = {}
    for q in walk_questions:
        for code, g in re.findall(r"(Q-[CF]\d+) \(([^)]*)\)", q):
            if len(g) > len(gloss.get(code, "")):
                gloss[code] = g
    for code, g in gloss.items():
        put(code, "Question", g[:1].upper() + g[1:])
    return names


def make_expander(names, unresolved):
    def expand(text):
        text = RANGE_RE.sub(r"\1 to \2", text)

        def rep(m):
            code = m.group(1)
            hit = names.get(code_key(code))
            if not hit:
                unresolved.add(code)
                return code
            return OPEN + hit[0] + SEP + code + SEP + hit[1] + CLOSE
        out = CODE_RE.sub(rep, text)
        return dedupe(out)  # "ST3 Ship the order" already names it: drop the repeated name
    return expand


def dedupe(out):
    res, pos = [], 0
    for m in TOKEN_RE.finditer(out):
        if m.start() < pos:
            continue
        res.append(out[pos:m.end()])
        name = m.group(0)[1:-1].split(SEP)[2]
        rest = out[m.end():]
        pos = m.end() + (len(name) + 1 if rest.lower().startswith(" " + name.lower()) else 0)
    res.append(out[pos:])
    return "".join(res)


def drop_heading(v, k):
    """Strip the row heading's own thing where a clause of the value opens with it: the heading already names it.
    A value that is nothing but the heading's things (an id naming several) repeats the heading: it is dropped too."""
    if not v or not k["items"]:
        return v, False
    rest = v
    for it in k["items"]:
        rest = re.sub(re.escape(OPEN + k["k"] + SEP + it["c"] + SEP) + "[^" + CLOSE + "]*" + re.escape(CLOSE), "", rest)
        rest = rest.replace(it["c"] + " " + it["n"], "")  # method steps are written as plain "number name"
    if not k["more"] and not re.sub(r"[;,.\s]|\band\b", "", rest):
        return "", True
    if len(k["items"]) != 1:
        return v, False
    tok = re.escape(OPEN + k["k"] + SEP + k["items"][0]["c"] + SEP) + "[^" + CLOSE + "]*" + re.escape(CLOSE)
    out = re.sub(r"(^|; |\. )" + tok + r"(?!['’]s\b)(?::|,)? ?(?=\S|$)", r"\1", v).strip()
    if out == v:
        return v, False
    if out in ("", ":", "."):
        return "", True
    return out[:1].upper() + out[1:], False


SKIP = ("a", "c", "id", "step")


def deep(obj, fn):
    if isinstance(obj, str):
        return fn(obj)
    if isinstance(obj, list):
        return [deep(x, fn) for x in obj]
    if isinstance(obj, dict):
        return {k: (v if k in SKIP else deep(v, fn)) for k, v in obj.items()}
    return obj


def strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, list):
        for x in obj:
            yield from strings(x)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k not in SKIP:
                yield from strings(v)


def field_label(full):
    if full in FIELD_LABEL:
        return FIELD_LABEL[full]
    attr = full.split(".")[1]
    if attr in FIELD_LABEL:
        return FIELD_LABEL[attr]
    a = attr[:-3] if attr.endswith("_id") else attr
    return a.replace("_", " ").capitalize()


def kind_label(entity):
    if entity in ENTITY_KIND:
        return ENTITY_KIND[entity][0]
    return re.sub(r"([a-z])([A-Z])", r"\1 \2", entity).capitalize()


# A numbered step is said with its sense: a step of the triage method or a step of the business flow. Method text
# (parts.csv, draft-part2.csv, the view files) always means the triage; walk and eShop text means the flow, except where
# it cites the method. "design method step 2" and the like cite a reference's own steps and are left as they are.
STEP_RE = re.compile(r"\b(?:(design method |diagnostic chain )|([Mm]ethod ))?([Ss])(teps?) (?=\d)")
SENSED_BEFORE = re.compile(r"(?i)\b(?:flow|triage) $")  # the step already says its sense: not prefixed again
TRIAGE_BEFORE = re.compile(r"(walk \d\d, |parts\.csv |step_needs, |[Pp]art \d |Its cost shows at |drafted from |come only at )$")
PART_RE = re.compile(r"(?<![\w-])([Pp])art (?=\d\b)")
BARE_STEP_RE = re.compile(r"(?<!flow )(?<!triage )(?<!design method )(?<!diagnostic chain )\b[Ss]teps? \d", re.I)
BARE_PART_RE = re.compile(r"(?<!method )(?<![\w-])[Pp]art \d\b", re.I)


def senses(text, method):
    def step(m):
        if m.group(1) or (not m.group(2) and SENSED_BEFORE.search(text[:m.start()])):
            return m.group(0)
        triage = method or m.group(2) or TRIAGE_BEFORE.search(text[:m.start()]) or re.match(r"\d\.\d", text[m.end():])
        word = "triage" if triage else "flow"
        cap = (m.group(2) or m.group(3))[0].isupper()
        return (word.capitalize() if cap else word) + " " + m.group(3).lower() + m.group(4) + " "
    out = STEP_RE.sub(step, text)
    return PART_RE.sub(lambda m: ("Method" if m.group(1) == "P" else "method") + " part ", out)


def load_glossary():
    """Term -> one plain sentence, and the eShop example where the glossary gives one."""
    g = {}
    with open(GLOSSARY, encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\| \*\*(.+?)\*\*[^|]*\| (.*?) \| (.*?) \| (.*?) \|\s*$", line)
            if not m:
                continue
            term, defn, _src, use = m.groups()
            text = defn.strip() if defn.strip() not in ("", "\u2014", "-") else use
            text = re.sub(r"\s*\[[^\]]*\]", "", text).replace('"', "").replace("**", "")
            first = re.split(r"(?<=[a-z)])\. |; ", text)[0].rstrip(".")
            eg = re.search(r"eShop: (.*)$", use)
            g[term] = {"d": first[:1].upper() + first[1:] + ".", "e": eg.group(1).rstrip(". ") + "." if eg else ""}
    return g


def entity_terms():
    terms = dict(ENTITY_TERM)
    for r in read("conceptual-model.csv"):
        for e in (x.strip() for x in r["logical_entities"].split(";")):
            if e and e not in terms:
                terms[e] = CONCEPT_TERM.get(r["concept"], r["concept"])
    return terms


def load_layouts(view_order):
    """Each view's sections in order, from view-layouts.csv, checked against the view's face tier."""
    problems = []
    face = {}
    for r in read("view-fields.csv"):
        if r["tier"] == "face":
            face.setdefault(r["view_id"], set()).add(r["attribute"])
    forms = {r["form"] for r in read("view-forms.csv")}
    layouts, jobs, view_forms = {}, {}, {}
    for r in sorted(read("view-layouts.csv"), key=lambda r: (r["view_id"], int(r["section_order"]))):
        vid = r["view_id"]
        attrs = [a.strip() for a in r["fields"].split(";") if a.strip()]
        layouts.setdefault(vid, []).append({"s": r["section"], "q": r["answers"], "f": attrs, "why": r["reason_here"]})
        jobs[vid] = r["job"]
        for f in (x.strip() for x in r["established_form"].split(";")):
            if f not in forms:
                problems.append(f"view-layouts.csv {vid} names a form not in view-forms.csv: {f}")
            elif f != "Triage method (ours)" and f not in view_forms.setdefault(vid, []):
                view_forms[vid].append(f)
    for vid in view_order:
        placed = [a for sec in layouts.get(vid, []) for a in sec["f"]]
        dup = sorted({a for a in placed if placed.count(a) > 1})
        missing = sorted(face.get(vid, set()) - set(placed))
        extra = sorted(set(placed) - face.get(vid, set()))
        for what, lst in (("placed twice", dup), ("on the face but in no section", missing), ("not on the face", extra)):
            if lst:
                problems.append(f"view-layouts.csv {vid}: {what}: " + ", ".join(lst))
    return layouts, jobs, view_forms, problems


# Tabletop exercises shown beside the walks: (key, package folder under ../tabletop/, choice label, way in, run).
# Each run reads its own play log, play-log-run<run>.csv; a second run is a second entry with its own key.
TABLETOPS = [("T01", "01-change-suspected", "Tabletop 01 (change suspected), run 1", "A change is suspected", 1)]
# old model names a tabletop package may still use, each read as the name that replaced it
SUPERSEDED = {r["old"]: r["new"] for r in read("triage-superseded.csv")}
TT_HELD = "eShop doesn't keep this"
TT_CAME = "a message in the shop's operations chat channel (inv)"  # arrival.md, "How"
KEY_RE = re.compile(r"\b(CHG-\d+|KE-\d+|CI-\d+|P\d\d|ST\d|S\d\d|e\d|L\d\d|FM\d+|RM\d+)\b")
ROLE_RE = re.compile(r"^(Responder|Incident commander|Communications lead|Part owners?)\b", re.I)
CLAUSE_SPLIT = re.compile(r"(?<=[.;]) (?=(?:CHG-\d+|KE-\d+|CI-\d+|P\d\d|ST\d|S\d\d|e\d|L\d\d|FM\d+|RM\d+|Responder|Incident commander"
                          r"|Communications lead|Part owners?|\()\b)")


def clause_keys(c):
    keys = set(KEY_RE.findall(c))
    for a, b in re.findall(r"\b(P\d\d) to (P\d\d)\b", c):
        keys |= {"P%02d" % i for i in range(int(a[1:]), int(b[1:]) + 1)}
    m = ROLE_RE.match(c.strip())
    if m:
        keys.add("role:" + m.group(1).lower().rstrip("s"))
    return keys


def load_tabletop(folder, step_ids, run):
    """A tabletop's values at each triage step, from its package: the arrival (always), the world facts and the filled
    prep slice as world-fact-scope.csv lets each be shown given what is in play, and the play log up to that step.
    Returns {step: {attr: (value, source)}}, {step: [play-log rows at that step]}, and the prep fields not held."""
    def rd(name):
        p = os.path.join(folder, name)
        if not os.path.exists(p):
            return []
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        for r in rows:  # a package keeps the field names it used; a superseded name reads as its new name
            fld = r.get("field") or ""
            for old, new in SUPERSEDED.items():
                if fld == old or fld.startswith(old + " "):
                    r["field"] = new + fld[len(old):]
        return rows

    def inv(r, v):
        return v + " (inv)" if r.get("invented", "").strip() == "yes" else v

    def plain(v):
        return re.sub(r"\b[Ff]low (steps?) ", r"\1 ", v)  # the builder says each step's sense itself

    arrival = {r["field"]: (inv(r, r["value"]), "arrival") for r in rd("arrival-fields.csv")}
    facts = {r["field"].replace(" (in play)", ""): (inv(r, r["value"]), "world fact") for r in rd("world-facts.csv")}
    not_held = set()
    for r in rd("prep-filled.csv"):
        if r["value"].startswith("not held"):
            not_held.add(r["field"])
        else:
            facts[r["field"]] = (plain(r["value"]), "prep slice (register)")
    scope = {r["field"]: r["shown_when"] for r in rd("world-fact-scope.csv")}
    if os.path.exists(os.path.join(folder, "play-log.csv")):
        raise SystemExit(f"CHECK FAILED: {folder} has play-log.csv; a play log is per run, play-log-run<N>.csv")
    log_name = f"play-log-run{run}.csv"
    log = rd(log_name)
    for r in log:
        if r["step"] not in step_ids:
            raise SystemExit(f"CHECK FAILED: {log_name} names triage step {r['step']}, which the method does not have")

    # Links that put one thing in play when another is: from the world facts and from the register.
    links = {}

    def link(a, b):
        links.setdefault(a, set()).add(b)
    named = {}  # a change or known error the play log names puts its part in play, as a hypothesis to test (2.1)
    for fld in ("Change.component_id", "KnownError.component_id", "Component.ci_id"):
        for c in CLAUSE_SPLIT.split(facts.get(fld, ("", ""))[0]):
            ks = clause_keys(c)
            for s in (k for k in ks if re.fullmatch(r"S\d\d", k)):
                for b in ks - {s}:
                    link(s, b)
                    named.setdefault(b, set()).add(s)
    calls = {}
    for r in read("subjects.csv", REG):
        if r["kind"] == "relationship" and r["from_id"] and r["to_id"]:
            calls.setdefault(r["from_id"], set()).add(r["to_id"])
    for r in read("steps.csv", REG):
        for m in (x.strip() for x in r["source"].split(";") if re.fullmatch(r"L\d\d", x.strip())):
            link(r["stage"], m)
    for r in read("expectations.csv", REG):
        if r["stage"]:
            link(r["stage"], r["expectation_id"])
    fm_of = {}
    for r in read("failure-modes.csv", REG):
        for k in [x.strip() for x in r["moves"].split(";")] + [x.strip() for x in r["part"].split(";")]:
            fm_of.setdefault(k, set()).add(r["mode_id"])
        if r["remedy"]:
            link(r["mode_id"], r["remedy"])

    def in_play(seed):
        keys = set(seed)
        for k in list(keys):
            keys |= named.get(k, set()) if k.startswith(("CHG-", "KE-")) else set()
        for s in [k for k in keys if re.fullmatch(r"S\d\d", k)]:
            for callee in calls.get(s, ()):  # V4: changes and known errors on the parts the placed part calls
                keys |= {x for x in links.get(callee, ()) if x.startswith(("CHG-", "KE-"))}
        for _ in range(3):
            for k in list(keys):
                keys |= links.get(k, set())
                keys |= fm_of.get(k, set())
        return keys

    def scoped(field, value, keys, logged):
        how = scope.get(field)
        if how == "always":
            return value
        if how == "part placed":
            return value if any(re.fullmatch(r"S\d\d", k) for k in keys) else ""
        if how == "stage placed":
            return value if any(re.fullmatch(r"ST\d", k) for k in keys) else ""
        if how == "clauses":
            core, tail = (value[:-6], " (inv)") if value.endswith(" (inv)") else (value, "")
            keep = [c for c in CLAUSE_SPLIT.split(core) if (clause_keys(c) & keys) or (not clause_keys(c) and logged)]
            return (" ".join(keep).rstrip(";").strip() + tail) if keep else ""
        raise SystemExit(f"CHECK FAILED: world-fact-scope.csv gives no rule for {field}")

    vals, recorded = {}, {}
    for i, sid in enumerate(step_ids):
        rows = [r for r in log if step_ids.index(r["step"]) <= i]
        logged = set()
        for r in rows:
            logged |= clause_keys(r["value"])
        keys = in_play({"P01", "role:responder"} | logged)
        v = {a: x for a, x in arrival.items()}
        for a, (val, src) in facts.items():
            s = scoped(a, val, keys, bool(logged))
            if s:
                v[a] = (s, src)
        for r in rows:  # the latest entry for a field is what the view shows; the running record keeps them all
            v[r["field"]] = (inv(r, plain(r["value"])) + " (" + r["source"].strip() + ")", r["source"].strip())
        vals[sid] = v
        recorded[sid] = [r for r in log if r["step"] == sid]
    return vals, recorded, not_held, log


# The supervisor report (FINDINGS.md finding 10): per triage step, what the responder concluded, on what evidence, how
# sure, what is not known and the decisions it puts to the supervisor, read from its running-record entries
# (IncidentEntry.says) and the readings it was handed. Nothing is added: a part the entry does not state reads so.
DECIDE = "SUPERVISOR DECISION POINT:"
SURE_RE = re.compile(r"^(High|Medium|Low)\b")
UNKNOWN_RE = re.compile(r"\b(not held|not shown|not placed|not known|unknown|untested|not run|not checked|pending|open|"
                        r"not ruled out|only proposed|approximate|not yet|caveat)\b", re.I)
READING_RE = re.compile(r"\b[IV]\d\d?[a-z]?\b")


def supervisor(log, sid, step_ids, names_of):
    """The report as play stood at triage step sid, in the order the responder reached the steps: every play-log row up
    to the last one recorded at sid (or, for a step with none, every row of the steps before it in the method)."""
    at = [k for k, r in enumerate(log) if r["step"] == sid]
    upto = log[:at[-1] + 1] if at else [r for r in log if step_ids.index(r["step"]) <= step_ids.index(sid)]
    order = list(dict.fromkeys(r["step"] for r in upto))
    out = []
    for st in order:
        e = {"step": st, "name": names_of[st], "concl": [], "ev": [], "sure": [], "unknown": [], "decide": [], "cur": st == sid}
        cited = []
        for r in (r for r in upto if r["step"] == st):
            v = r["value"].strip()
            if r["source"].strip() != "responder":
                e["ev"].append(field_label(r["field"]) + ", handed (" + r["source"].strip() + "): " + v +
                               (" (inv)" if r.get("invented", "").strip() == "yes" else ""))
                continue
            if r["field"] != "IncidentEntry.says":
                e["concl"].append(field_label(r["field"]) + ": " + v)
                continue
            head, *asks = v.split(DECIDE)
            e["decide"] += [a.strip() for a in asks if a.strip()]
            keep = []
            for sentence in (x for x in re.split(r"(?<=\.) (?=[A-Z])", head.strip()) if x):
                if SURE_RE.match(sentence):
                    e["sure"].append(sentence)
                    continue
                keep.append(sentence)
                e["unknown"] += [c.strip().rstrip(".") for c in re.split(r"; |\. ", sentence) if UNKNOWN_RE.search(c)]
            if keep:
                e["concl"].append(" ".join(keep))
            cited += READING_RE.findall(v)
        if cited:
            e["ev"].insert(0, "Readings cited in the answer: " + ", ".join(dict.fromkeys(cited)))
        out.append(e)
    return out


def main():
    views ={r["view_id"]: {"name": r["name"], "task": r["task"], "steps": [x.strip() for x in r["steps_served"].split(";")]}
             for r in read("views.csv")}
    view_order = [r["view_id"] for r in read("views.csv")]
    layouts, jobs, view_forms, layout_problems = load_layouts(view_order)
    for vid in views:
        views[vid]["job"] = jobs.get(vid, "")
        views[vid]["forms"] = view_forms.get(vid, [])
    meaning = {r["entity"] + "." + r["attribute"]: r["meaning"] for r in read("triage-data-model.csv")}

    # A step's next action names views by id (V4); the page names them by their title instead.
    view_ref = re.compile(r"\b(V\d[a-z]?)\b")
    step_next = {r["step_id"]: view_ref.sub(lambda m: "\u201c" + views[m.group(1)]["name"] + "\u201d", r["responder_does_next"])
                 for r in read("view-steps.csv")}
    steps = []
    for part, rows in (("1", read("parts.csv")), ("2", read("draft-part2.csv"))):
        for r in rows:
            steps.append({"id": r["step"], "name": r["name"], "question": r["question"], "produces": r["produces"],
                          "next": step_next.get(r["step"], ""), "standing": "(standing check)" in r["name"], "part": part})
    step_views = {r["step_id"]: [v.strip() for v in r["view_ids"].split(";")] for r in read("view-steps.csv")}
    step_name = {r["step"]: r["name"] for r in read("steps.csv", REG)}

    walks = {}
    for r in read("view-ways-in.csv"):
        if r["walk"].startswith("walk "):
            walks[walk_of(r["walk"])] = {"way_in": r["way_in"], "opens_on": r["opens_on"], "moves_to": r["moves_to"]}
    walk_rows = {}
    questions = []
    for path in sorted(glob.glob(os.path.join(HERE, "walk-0*.csv"))):
        n = os.path.basename(path)[5:7]
        walks.setdefault(n, {"way_in": "", "opens_on": "", "moves_to": ""})
        with open(path, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                questions.append(r["question"])
                walk_rows[(n, r["step"])] = {
                    "sees": r["responder_sees"],
                    "value": r["eshop_value"],
                    "verdict": r["verdict"],
                    "breaks": r.get("breaks_belong_to", ""),
                }

    names = load_register(questions)
    ent_term = entity_terms()
    glossary = load_glossary()
    unresolved = set()
    expand = make_expander(names, unresolved)

    values = {}
    general = {}
    for r in read("triage-data-model-eshop.csv"):
        entry = {"status": r["status"], "value": r["eshop_value"], "scenario": r["scenario"]}
        if r["scenario"].startswith("walk "):
            values[(walk_of(r["scenario"]), r["entity_attribute"])] = entry
        else:
            general[r["entity_attribute"]] = entry

    def cell(n, attr, vals=None):
        if n in tts:
            e = vals.get((n, attr))
            if e is not None:
                return {"v": e["value"].strip(), "gap": "", "nowalk": False}
            return {"v": "", "gap": TT_HELD if attr in tts[n]["not_held"] else "", "nowalk": False}
        e = values.get((n, attr))
        if e is not None:
            v = e["value"].strip()
            return {"v": "" if v in EMPTY_VALUES else v, "gap": GAP_OF_STATUS.get(e["status"], ""), "nowalk": False}
        g = general.get(attr)
        if g is None:
            return {"v": "", "gap": NOT_MAPPED, "nowalk": False}
        # A review or close row may describe other walks: take its status, never its value.
        return {"v": "", "gap": GAP_OF_STATUS.get(g["status"], ""), "nowalk": True}

    def thing(n, entity, attr, vals=None):
        """Line 1 of a row: the kind, and the register things this walk names for it, taken from the row's own value
        or its entity's id, never from another field's value (which would name only the things that field is about)."""
        kind, prefix = ENTITY_KIND.get(entity, (kind_label(entity), None))
        src = vals if vals is not None else values
        items = []
        if prefix == "step":
            e = src.get((n, "Step.id"))
            if e:
                for num in re.findall(r"(?:^|; )(\d+) ", e["value"]):
                    if num in step_name:
                        items.append({"c": num, "n": step_name[num]})
        elif prefix:
            cands = [src.get((n, attr)), src.get((n, entity + ".id"))]
            for e in cands:
                if not e:
                    continue
                for c in CODE_RE.findall(RANGE_RE.sub(r"\1 to \2", e["value"])):
                    hit = names.get(code_key(c))
                    if code_key(c)[0] == prefix and hit and all(i["c"] != c for i in items):
                        items.append({"c": c, "n": hit[1]})
                if items:
                    break
        return {"k": kind, "t": ent_term.get(entity, ""), "e": entity, "items": items[:3], "more": max(0, len(items) - 3)}

    fields = {}
    for r in read("view-fields.csv"):
        if r["tier"] == "link":
            continue
        fields.setdefault((r["view_id"], r["step_id"]), []).append(r)

    step_ids = [s["id"] for s in steps]
    # The tabletops: each step's values as play stood then (see load_tabletop), and what the responder recorded per step.
    tts, tt_vals, tt_rows = {}, {}, {}
    ways = {r["way_in"]: r for r in read("view-ways-in.csv")}
    step_names = {s["id"]: s["name"] for s in steps}
    for key, folder, label, way, run in TABLETOPS:
        by_step, recorded, not_held, log = load_tabletop(os.path.join(os.path.dirname(HERE), "tabletop", folder), step_ids, run)
        tts[key] = {"recorded": {sid: [{"f": field_label(r["field"]), "a": r["field"], "v": r["value"], "src": r["source"]} for r in rows]
                                 for sid, rows in recorded.items()}, "not_held": not_held,
                    "sup": {sid: supervisor(log, sid, step_ids, step_names) for sid in step_ids}}
        walks[key] = {"way_in": way, "opens_on": ways[way]["opens_on"], "moves_to": ways[way]["moves_to"], "label": label,
                      "came": TT_CAME}
        for sid, v in by_step.items():
            tt_vals[(key, sid)] = {(key, a): {"status": "tabletop", "value": x, "scenario": src} for a, (x, src) in v.items()}
        for sid, rows in recorded.items():
            if rows:
                tt_rows[(key, sid)] = "; ".join(field_label(r["field"]) + ": " + r["value"] + " (" + r["source"] + ")" for r in rows)
    pages = {}
    for n in sorted(walks):
        for i, s in enumerate(steps):
            sid = s["id"]
            vals = tt_vals.get((n, sid))
            shown = []
            for vid in step_views.get(sid, []):
                face, click = [], []
                for r in fields.get((vid, sid), []):
                    w = r["ways_in"]
                    ent, att = r["attribute"].split(".")
                    item = {"a": r["attribute"], "k": thing(n, ent, r["attribute"], vals), "l": field_label(r["attribute"]), "m": meaning.get(r["attribute"], ""),
                            "rec": r["recorded_here"] == "yes", **cell(n, r["attribute"], vals)}
                    if r["tier"] == "face":
                        # A tabletop's face: what every way in shows, what the walked ways in all show, and any field it holds a value for.
                        if w.startswith("every way in") or w == "all five walks" or f"walk {n}" in w.split("; ") or (n in tts and item["v"]):
                            face.append(item)
                    elif r["tier"] == "one click":
                        click.append(item)
                shown.append({"id": vid, "face": face, "click": click})
            if n in tts:
                earlier = [{"step": e, "name": steps[j]["name"], "sees": tt_rows[(n, e)]}
                           for j, e in enumerate(step_ids[:i]) if (n, e) in tt_rows]
                pages[f"{n}|{sid}"] = {"views": shown, "walk": None, "earlier": earlier, "tt": tts[n]["recorded"][sid],
                                       "sup": tts[n]["sup"][sid]}
                continue
            earlier = [{"step": e, "name": steps[j]["name"], "sees": walk_rows[(n, e)]["sees"]}
                       for j, e in enumerate(step_ids[:i]) if (n, e) in walk_rows]
            pages[f"{n}|{sid}"] = {"views": shown, "walk": walk_rows.get((n, sid)), "earlier": earlier}

    method_side = deep({"views": views, "layouts": layouts, "view_order": view_order, "steps": steps, "walks": walks},
                       lambda t: senses(t, True))
    method_side["pages"] = deep(pages, lambda t: senses(t, False))
    for page in method_side["pages"].values():
        for v in page["views"]:
            for f in v["face"] + v["click"]:
                f["m"] = senses(f["m"], True)
    data = deep(method_side, expand)
    data["parts"] = METHOD_PARTS
    data["views_of"] = step_views
    data["v0_decides"] = V0_DECIDES
    data["d2"] = {n: drawing_d2(n, values, names, step_name) for n in walks if n not in tts}
    data["stmt"] = {n: statement(n, values, step_name, expand) for n in walks if n not in tts}
    data["chk"] = {n: standard_check(n, values, expand) for n in walks if n not in tts}
    for (n, sid), v in tt_vals.items():  # a tabletop's drawing and sentence as play stood at each triage step
        data["d2"][n + "|" + sid] = drawing_d2(n, v, names, step_name)
        for f in data["d2"][n + "|" + sid].get("unplaced", []):  # a flow's edges can name another flow's code
            f["from"], f["to"] = expand(f["from"]), expand(f["to"])
        data["stmt"][n + "|" + sid] = statement(n, v, step_name, expand)
        data["chk"][n + "|" + sid] = standard_check(n, v, expand)

    used_terms, term_problems = set(FIXED_TERMS), []
    for key, page in data["pages"].items():
        for v in page["views"]:
            for f in v["face"] + v["click"]:
                t = f["k"]["t"]
                if t not in glossary:
                    term_problems.append(f"{v['id']} labels {f['k']['k']} ({f['k']['e']}) with no glossary entry (term: {t or 'none'})")
                used_terms.add(t)
    term_problems += [f"the page labels {t} with no glossary entry" for t in FIXED_TERMS if t not in glossary]
    data["glossary"] = {t: {k: expand(x) for k, x in glossary[t].items()} for t in sorted(used_terms) if t in glossary}

    for page in data["pages"].values():
        for v in page["views"]:
            for f in v["face"] + v["click"]:
                f["v"], f["same"] = drop_heading(f["v"], f["k"])

    problems = layout_problems + sorted(set(term_problems)) + check(data, values, walk_rows, unresolved, tt_vals, tt_rows)
    loose = sorted({m.group(0) for s in strings(data) for m in list(BARE_STEP_RE.finditer(s)) + list(BARE_PART_RE.finditer(s))})
    loose += sorted({m.group(0) + " (template)" for m in list(BARE_STEP_RE.finditer(PAGE)) + list(BARE_PART_RE.finditer(PAGE))})
    if loose:
        problems.append("a step or part said without its sense (triage step, flow step, method part): " + ", ".join(loose))
    # In the template a code is allowed only as a small code span followed by its name.
    static_bare = BARE_RE.findall(re.sub(r'<span class="code">[^<]*</span>(?::)? (?:<span class="nm">)?[A-Z]', "", PAGE))
    if static_bare:
        problems.append("bare codes in the page template: " + ", ".join(sorted(set(static_bare))))
    if problems:
        for p in problems:
            print("CHECK FAILED:", p, file=sys.stderr)
        sys.exit(1)
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    header = (
        "<!-- THIS FILE IS GENERATED. DO NOT EDIT DIRECTLY.\n"
        "     Source: model/ (views.csv, view-fields.csv, view-steps.csv,\n"
        "             view-ways-in.csv, parts.csv, draft-part2.csv, walk-0N-*.csv, triage-data-model.csv,\n"
        "             triage-data-model-eshop.csv) and the stage kit's eShop example register (code names; see find_register)\n"
        "     Builder: model/build_views_page.py\n"
        "     Build: cd model && python3 -I build_views_page.py\n"
        "-->\n"
    )
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(header + PAGE.replace("__DATA__", blob))
    print(f"wrote {OUT}: {len(pages)} walk-and-step pages; check passed: no bare register codes, no other walk's values, "
          f"every term label in the glossary ({len(data['glossary'])} terms), every step and part said with its sense")


def walk_steps(n, values):
    e = values.get((n, "Step.id"))
    return re.findall(r"(?:^|; )(\d+) ", e["value"]) if e else []


def walk_codes(n, values, attr, prefix):
    e = values.get((n, attr))
    return [c for c in CODE_RE.findall(e["value"]) if code_key(c)[0] == prefix] if e else []


def drawing_d2(n, values, names, step_name):
    """D2, where on the flow: the flow, its stages in order, their flow steps, the placed ones, and the components
    that carry the placed flow steps (participation.csv), each with who runs it as the walk reads it."""
    flows = {r["flow_id"]: r for r in read("flows.csv", REG)}
    fc = (walk_codes(n, values, "Flow.id", "F") or [""])[0]
    placed = walk_steps(n, values)
    stage_of = {r["step"]: r["stage"] for r in read("steps.csv", REG)}
    cur = set(walk_codes(n, values, "Stage.id", "ST")) | {stage_of[s] for s in placed if s in stage_of}
    if any(e.get("status") == "tabletop" for e in values.values()):
        # A tabletop's responder records the placement in the running record (IncidentEntry.says), not in Stage.id.
        cur |= set(walk_codes(n, values, "IncidentEntry.says", "ST"))
    if not fc and cur:
        fc = next((r["flow"] for r in read("stages.csv", REG) if r["stage"] in cur), "")
    if not fc and not placed and not cur:
        return drawing_d2_unplaced(names, step_name, flows, stage_of)
    stages = []
    for r in sorted((r for r in read("stages.csv", REG) if r["flow"] == fc), key=lambda r: int(r["order"])):
        stages.append({"c": r["stage"], "n": names[code_key(r["stage"])][1], "cur": r["stage"] in cur,
                       "steps": [{"c": s, "n": step_name[s], "on": s in placed} for s, st in stage_of.items() if st == r["stage"]]})
    run_by = (values.get((n, "ComponentFlow.run_by")) or {}).get("value", "")
    third = (values.get((n, "Subscription.is_third_party")) or {}).get("value", "")
    named = walk_codes(n, values, "Component.id", "S")
    movers = walk_codes(n, values, "MoveComponent.component_id", "S")
    comps = {}
    for r in read("participation.csv", REG):
        if r["step"] in placed and code_key(r["subject_id"]) in names:
            c = comps.setdefault(r["subject_id"], {"c": r["subject_id"], "n": names[code_key(r["subject_id"])][1], "steps": []})
            if r["step"] not in c["steps"]:
                c["steps"].append(r["step"])
    for c in comps.values():
        code = c["c"]
        near = ""
        if code in run_by:
            before, after = run_by.split(code, 1)
            near = before[-30:] + code + after[:30]
        if near and re.search(r"not (known|recorded)", near):
            c["run"], src = "?", run_by
        elif near and run_by.startswith("we"):
            c["run"], src = "we", run_by
        elif run_by.startswith("we") and "every part" in run_by and code in movers:
            c["run"], src = "we", run_by
        elif code in named and "third party" in run_by + third:
            c["run"], src = "third", run_by + third
        else:
            c["run"], src = "?", ""
        c["inv"] = "(inv" in src
    f = flows.get(fc, {})
    return {"c": fc, "n": names[code_key(fc)][1] if fc else "", "from": short(f.get("starts_at", ""), cap=60),
            "to": short(f.get("ends_at", ""), cap=60), "stages": stages, "comps": list(comps.values())}


def drawing_d2_unplaced(names, step_name, flows, stage_of):
    """D2 before anything is placed: the flow map is design data, known before any incident, and is what the responder
    places the incident against. Every flow the register holds, its stages in order with their flow steps, none filled,
    and the components that carry each flow step (participation.csv)."""
    carriers = {}
    for r in read("participation.csv", REG):
        if code_key(r["subject_id"]) in names:
            c = carriers.setdefault(r["subject_id"], {"c": r["subject_id"], "n": names[code_key(r["subject_id"])][1], "steps": []})
            if r["step"] not in c["steps"]:
                c["steps"].append(r["step"])
    stage_rows = sorted(read("stages.csv", REG), key=lambda r: int(r["order"]))
    out = []
    for fc, f in flows.items():
        stages, mine = [], set()
        for r in (r for r in stage_rows if r["flow"] == fc):
            sts = [{"c": s, "n": step_name[s], "on": False} for s, st in stage_of.items() if st == r["stage"]]
            mine |= {s["c"] for s in sts}
            stages.append({"c": r["stage"], "n": names[code_key(r["stage"])][1], "cur": False, "steps": sts})
        comps = [{"c": c["c"], "n": c["n"], "steps": sorted((s for s in c["steps"] if s in mine), key=lambda s: int(s) if s.isdigit() else 999)}
                 for c in sorted(carriers.values(), key=lambda c: code_key(c["c"])) if any(s in mine for s in c["steps"])]
        out.append({"c": fc, "n": names[code_key(fc)][1], "from": short(f.get("starts_at", ""), cap=60),
                    "to": short(f.get("ends_at", ""), cap=60), "stages": stages, "comps": comps})
    return {"c": "", "n": "", "stages": [], "comps": [], "unplaced": out}


def statement(n, values, step_name, expand):
    """V7's sentence, in the impact statement standard's shape (IMPACT-STATEMENT-FORM.md, "The shape,
    in one paragraph"), from this walk's own values. A slot the walk does not fill reads "not known"."""
    def v(attr):
        e = values.get((n, attr))
        t = e["value"].strip() if e else ""
        if t in EMPTY_VALUES or t == "blank":
            return None
        return expand(senses(re.sub(r"^blank: ", "", t), False))
    units = {}
    for r in read("step-impact.csv", REG):
        units.setdefault(r["step"], []).append(r["unit"].strip().strip('"'))
    cand = [u for s in walk_steps(n, values) for u in units.get(s, [])]
    state_words = {w.strip(",.;") for w in ((values.get((n, "Case.last_state")) or {}).get("value", "")).split() if w[:1].isupper()}
    pick = [u for u in cand if any(w and w in u for w in state_words)] or cand
    unit = " or ".join(dict.fromkeys(pick)) or None
    def slot(x):
        return ["v", x] if x else ["x", "not known"]
    base = v("Baseline.method") or v("Baseline.measure_id")
    return [slot(v("ImpactStatement.impacted")), ["t", " "], slot(unit), ["t", ", for "], slot(v("Expectation.party_id")),
            ["t", ", from "], slot(v("ImpactStatement.window_start")), ["t", "; ends: "], slot(v("ImpactStatement.window_end")),
            ["t", "; against normal: "], slot(base), ["t", ". The problem is "], slot(v("ImpactStatement.fault_locus")),
            ["t", "; the cause is "], ["x", "not known"], ["t", ". Not affected: "], slot(v("ImpactStatement.not_affected")),
            ["t", ". How the figures are known: "], slot(v("ImpactStatement.figure_basis")), ["t", "."]]


# V7's check against the impact statement standard (IMPACT-STATEMENT-FORM.md, "The elements"), finding
# 15: each element the shape's sentence does not carry, with this walk's value or a prompt. The four consequence
# categories and the next update have no field in the model: they are always prompted, and "none known (not
# measured)" is a valid entry.
CATEGORY_PROMPT = "not stated: write it, or \u201cnone known (not measured)\u201d"
CHECK_ITEMS = [("Consequence for customers", None), ("Financial consequence", None),
               ("Legal, risk and compliance consequence", None), ("Operational consequence (calls, chats, staff time)", None),
               ("Against normal: the baseline and how it is set", ("Baseline.method", "Baseline.measure_id")),
               ("How each figure is known: measured, estimated or not measured", ("ImpactStatement.figure_basis",)),
               ("What is not affected", ("ImpactStatement.not_affected",)),
               ("Where the problem sits", ("ImpactStatement.fault_locus",)),
               ("Who owns the part located", ("Component.owner_party_id",)),
               ("Next update, and what changed since the last", None)]


def standard_check(n, values, expand):
    def v(attr):
        e = values.get((n, attr))
        t = e["value"].strip() if e else ""
        if t in EMPTY_VALUES or t == "blank":
            return None
        return expand(senses(re.sub(r"^blank: ", "", t), False))
    out = []
    for label, attrs in CHECK_ITEMS:
        val = next((x for x in (v(a) for a in attrs or ()) if x), None)
        ask = None if val else (CATEGORY_PROMPT if attrs is None else "not stated: write it, or say it is not known")
        out.append([label, val, ask])
    return out


def check(data, values, walk_rows, unresolved, tt_vals, tt_rows):
    problems = []
    if unresolved:
        problems.append("codes with no name in the register: " + ", ".join(sorted(unresolved)))
    bare = set()
    for s in strings(data):
        bare.update(BARE_RE.findall(TOKEN_RE.sub("", s)))
        for tok in TOKEN_RE.findall(s):
            kind, code, name = tok[1:-1].split(SEP)
            if not name.strip():
                bare.add(code)
    if bare:
        problems.append("bare register codes left in the output: " + ", ".join(sorted(bare)))
    for key, page in data["pages"].items():
        n, sid = key.split("|")
        own = tt_vals.get((n, sid), values)  # a tabletop page shows only its own values, as play stood at that step
        for v in page["views"]:
            for f in v["face"] + v["click"]:
                if f["v"] and ((n, f["a"]) not in own or f["nowalk"]):
                    problems.append(f"walk {n} step {sid}: {f['a']} shows a value that is not this walk's")
        if page["walk"] is not None and (n, sid) not in walk_rows:
            problems.append(f"walk {n} step {sid}: walk row from another walk")
        for e in page["earlier"]:
            if (n, e["step"]) not in (tt_rows if (n, sid) in tt_vals else walk_rows):
                problems.append(f"walk {n} step {sid}: running record holds another walk's step {e['step']}")
    return problems


PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Business-flow incident response: what the responder sees, step by step (eShop walks)</title>
<style>
:root{--ink:#1d232b;--mute:#5b6570;--line:#d9dee4;--bg:#f6f7f9;--card:#fff;
--hold:#1f7a3a;--holdbg:#e3f4e8;--part:#8a5a00;--partbg:#fdf1d8;--brk:#a32020;--brkbg:#fbe3e3;--grey:#555;--greybg:#eceef1;
--gap:#7a1fa2;--gapbg:#f3e6f9;--inv:#0b5cad;--invbg:#e3effb;--here:#2b4a6f}
*{box-sizing:border-box}
body{margin:0;font:16px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--bg)}
body:not(.notes) .rn{display:none!important}
body.notes .ro{display:none!important}
main{max-width:640px;margin:0 auto;padding:12px 12px 48px}
h1{font-size:1.2rem;margin:4px 0 4px}
.lead{font-size:.92rem;margin:0 0 6px}
.lead+.lead{color:var(--mute)}
label{display:block;font-weight:600;font-size:.9rem;margin:10px 0 4px}
label.tog{display:flex;gap:8px;align-items:flex-start;font-weight:400;font-size:.86rem;margin:10px 0 0;color:var(--mute)}
label.tog input{margin-top:3px}
select{width:100%;font-size:1rem;padding:10px;border:1px solid var(--line);border-radius:8px;background:#fff;color:var(--ink)}
.note{color:var(--mute);font-size:.82rem;margin:4px 0 0}
.mini{font-size:.82rem;color:var(--mute);margin:10px 0 0;padding:8px 10px;background:#fff;border:1px solid var(--line);border-radius:8px}
.mini div{margin:2px 0}
.card{background:var(--card);border:1px solid var(--line);border-left:5px solid #6b7f95;border-radius:8px;margin:14px 0;padding:10px 12px}
.card.v0{border-left-color:#2b4a6f;background:#f9fbfd}
.card.v0>details{margin-top:0}
.card.v0>details>summary{padding:0}
.card.v0>details>summary h2{display:inline}
.card.v0>details>summary .sub{display:block}
.card.step{border-left-color:#444}
.card h2{font-size:1.05rem;margin:0 0 2px}
.vq{font-size:1rem;font-weight:600;margin:2px 0 4px;color:var(--ink)}
.sec{margin-top:12px;padding-top:8px;border-top:2px solid #c9d5e3}
.sec h3{font-size:.98rem;margin:0;color:#2b4a6f}
.secq{font-size:.82rem;color:var(--mute);margin:0 0 2px}
.sec ul.fields li:first-child{border-top:0}
.walkname{font-size:.85rem;color:var(--mute);margin:0 0 6px}
.sub{font-size:.85rem;color:var(--mute);font-weight:400}
ul.fields{list-style:none;margin:0;padding:0}
ul.fields li{border-top:1px solid var(--line);padding:8px 0}
.thing{font-size:.9rem}
.fld+.fld{margin-top:6px}
.thing b{font-weight:700}
.code{font-size:max(12px,.8em);color:var(--mute);font-weight:400;letter-spacing:.02em}
.nm{font-weight:600}
.val{font-size:.95rem;margin-top:2px;overflow-wrap:anywhere}
.fl{color:var(--mute)}
.val.clamp{display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden;cursor:pointer}
.more{font-size:.8rem;color:var(--inv);cursor:pointer;margin-top:2px}
.none{color:var(--mute);font-style:italic}
.gm{color:var(--gap);font-size:max(12px,.85em);margin-left:4px}
.tag{display:inline-block;font-size:.75rem;font-weight:600;padding:1px 7px;border-radius:10px;margin:3px 4px 0 0}
.tag.gap{color:var(--gap);background:var(--gapbg);border:1px dashed var(--gap)}
.tag.rec{color:#2b4a6f;background:#e6edf5}
.tag.from{color:var(--grey);background:var(--greybg)}
.inv{color:var(--inv);background:var(--invbg);font-weight:600;border-radius:4px;padding:0 3px;font-size:.85em}
.verdict{display:inline-block;font-weight:700;padding:2px 10px;border-radius:12px;font-size:.9rem}
.verdict.holds{color:var(--hold);background:var(--holdbg)}
.verdict.partly{color:var(--part);background:var(--partbg)}
.verdict.breaks{color:var(--brk);background:var(--brkbg)}
.verdict.other{color:var(--grey);background:var(--greybg)}
.q{font-size:1rem;font-weight:600;margin:4px 0 8px}
.row{margin:8px 0}
.row .k{font-size:.8rem;color:var(--mute);font-weight:600;text-transform:uppercase;letter-spacing:.03em}
details{margin-top:8px}
summary{cursor:pointer;font-weight:600;font-size:.92rem;padding:8px 0;color:#2b4a6f}
details.tech{margin-top:2px}
details.tech>summary{font-size:.78rem;font-weight:400;color:var(--mute);padding:2px 0}
.raw{font-size:.76rem;color:var(--mute);font-family:ui-monospace,Menlo,Consolas,monospace;word-break:break-all}
.techtext{font-size:.8rem;color:var(--mute)}
.empty{color:var(--mute);font-size:.9rem;font-style:italic}
ol.earlier{margin:4px 0 8px;padding-left:20px;font-size:.9rem}
ol.earlier li{margin:4px 0}
.intro{margin:6px 0 4px;padding:6px 9px;background:#f2f5f9;border-radius:6px;font-size:.84rem;line-height:1.38}
.intro div{margin:2px 0}
.intro b{color:#2b4a6f}
.intro mark{background:#ffe9a8;color:var(--ink);font-weight:700;border-radius:3px;padding:0 2px}
.intro a{color:#2b4a6f;text-decoration:none;border-bottom:1px dotted #2b4a6f}
details.why{margin-top:0}
details.why>summary{font-size:.78rem;font-weight:400;color:var(--mute);padding:2px 0}
details.why p,details.why li{font-size:.8rem;color:var(--mute);margin:2px 0}
details.why ol{margin:2px 0;padding-left:18px}
.key ul{padding-left:0;list-style:none;margin:0}
.key li{padding:6px 0;border-top:1px solid var(--line);font-size:.9rem}
button.term{font:inherit;color:inherit;background:none;border:0;padding:0;border-bottom:1px dotted currentColor;cursor:help}
#def{position:absolute;z-index:9;max-width:300px;background:#1d232b;color:#fff;font-size:.86rem;line-height:1.35;padding:8px 10px;border-radius:8px;box-shadow:0 4px 14px rgba(0,0,0,.25)}
#def i{color:#cfe0f5}
details.words{background:#fff;border:1px solid var(--line);border-radius:8px;padding:0 10px;margin:8px 0 0}
details.words dl{margin:0 0 8px}
details.words dt{font-weight:700;font-size:.9rem;margin-top:6px}
details.words dd{margin:0;font-size:.86rem}
details.words dd i{color:var(--mute)}
.fig{margin:6px 0 8px;padding:8px;border:1px solid var(--line);border-radius:8px;background:#fbfcfd}
.fig .ft{font-size:.78rem;font-weight:700;color:var(--mute);text-transform:uppercase;letter-spacing:.04em;margin:0 0 4px}
.fig .fkey{font-size:.78rem;color:var(--mute);margin-top:6px;line-height:1.5}
.fig .fkey span{display:inline-block;margin-right:10px}
.d1row{margin:4px 0}
.d1lab{font-size:.8rem;color:var(--ink)}
.d1dots{display:flex;flex-wrap:wrap;gap:3px;margin-top:2px}
.dot{display:flex;flex-direction:column;align-items:center;width:24px;background:none;border:0;padding:0;cursor:pointer;color:var(--ink);font:inherit}
.dot i{display:block;width:18px;height:18px;border-radius:50%;border:2px solid #6b7f95;font-style:normal;font-size:12px;line-height:14px;text-align:center;color:var(--hold)}
.dot.cur i{background:var(--here);border-color:var(--here)}
.dot.done i{border-color:var(--hold)}
.dot small{font-size:.76rem;line-height:1.2}
.dot.cur small{font-weight:700}
.dot.pill{width:auto}
.dot.pill i{width:auto;min-width:28px;height:20px;border-radius:10px;border-style:dashed;padding:0 3px;font-size:.76rem;color:var(--ink);line-height:16px}
.dot.pill.cur i{color:#fff}
.dot.pill.done i{color:var(--hold)}
.d1row.grey{color:var(--mute)}
.d1row.grey .d1lab{color:var(--mute);background:var(--greybg);border-radius:4px;padding:2px 6px;display:inline-block}
.chips{display:flex;flex-wrap:wrap;gap:4px;margin-top:6px;align-items:center;font-size:.8rem}
.chip{font:inherit;font-size:.8rem;border:1px solid #9fb3c8;background:#eef3f8;color:#1d3550;border-radius:12px;padding:2px 8px;cursor:pointer}
.chip.off{background:var(--greybg);color:var(--mute);border-color:var(--line);cursor:default}
.d2lab{font-size:.78rem;font-weight:700;color:var(--mute);margin:6px 0 2px}
.d2flow{font-size:.9rem}
.srows{display:flex;flex-direction:column;gap:3px}
.srow{display:flex;gap:6px;align-items:center}
.seg{flex:0 0 52%;border:1px solid #9fb3c8;background:#fff;border-radius:4px;padding:2px 5px;font-size:.8rem}
.seg.cur{background:var(--here);color:#fff;border-color:var(--here);font-weight:700}
.seg.cur .code{color:#dde6ef}
.ticks{display:flex;flex-wrap:wrap;gap:2px;border:0;padding:0;background:none}
.tick{min-width:1.6rem;text-align:center;font-size:.76rem;border:1px solid #9fb3c8;border-radius:3px;background:#fff;padding:1px 2px}
.tick.on{background:var(--here);color:#fff;border-color:var(--here);font-weight:700}
ul.d2steps{margin:2px 0 0;padding-left:0;list-style:none;font-size:.84rem}
ul.d2steps li{margin:1px 0}
ul.d2steps b{color:var(--here)}
.comp{display:inline-block;font-size:.8rem;border:2px solid #6b7f95;border-radius:12px;padding:1px 8px;margin:2px 4px 0 0;background:#fff}
.comp.third{border-style:dashed}
.comp.unk{border-color:#b0b8c1;border-style:dotted}
.comp .q2{font-weight:700;color:var(--brk)}
.d2mini{display:flex;gap:3px;align-items:center;margin-top:4px;font-size:.78rem;color:var(--mute)}
.stmt{margin:6px 0 8px;padding:10px;border:2px solid var(--here);border-radius:8px;background:#f4f8fc}
.stmt p{margin:4px 0;font-size:.95rem}
.stmt .nk{color:var(--brk);font-style:italic}
.stmt .k{font-size:.8rem;color:var(--mute);font-weight:700;text-transform:uppercase;letter-spacing:.03em}
ul.chk{margin:4px 0 0;padding-left:0;list-style:none;font-size:.88rem}
ul.chk li{padding:4px 0;border-top:1px solid var(--line)}
.card.sup{border-left-color:#7a4a00;background:#fffdf7}
.sup h3{font-size:.98rem;margin:8px 0 0;color:#2b4a6f}
.sup .moves{font-size:.86rem;margin:4px 0 6px}
dl.sup{margin:4px 0 0}
dl.sup dt{font-size:.76rem;color:var(--mute);font-weight:700;text-transform:uppercase;letter-spacing:.03em;margin-top:8px}
dl.sup dd{margin:2px 0 0;font-size:.92rem;overflow-wrap:anywhere}
dl.sup dd ul{margin:0;padding-left:18px}
dl.sup dd.ask{background:#fdf1d8;border-radius:6px;padding:4px 8px}
.sup details{border-top:1px solid var(--line);margin-top:6px}
</style>
</head>
<body>
<main>
<h1>What the responder sees at each step of triage</h1>
<p class="lead">This page tries out the screens a responder would use to triage an incident: to find out whether anything is harmed and how much, and then where the fault is. They are tried on eShop, a sample online shop whose code serves as the worked example; no real incident happened there.</p>
<p class="lead">Each <button type="button" class="term" data-t="Walk">walk</button> is one made-up incident, named by how it came in (its <button type="button" class="term" data-t="Way in">way in</button>), taken through the <button type="button" class="term" data-t="Triage step">triage steps</button> one by one. Where eShop holds no value, the walk made one up; turn on review notes to see which values are invented and why others are missing. Underlined words show their meaning when tapped. Draft: the screens are named and fed, not designed.</p>
<details class="words" id="words"><summary>Words used here</summary><dl id="wordlist"></dl></details>

<label for="walk">Walk: one made-up incident, named by how it came in</label>
<select id="walk"></select>
<label for="step">Triage step</label>
<select id="step"></select>
<label class="tog"><input type="checkbox" id="notes"> <span>Show review notes: the walk's verdict per step, why a value is missing, which values were made up, and the data model's names</span></label>
<div class="mini ro">
<div><span class="none">not known</span>: the walk has no value here.</div>
<div><span class="gm">&#9671;</span> eShop holds no source for this field; any value was worked out by hand for the walk. Review notes say why.</div>
</div>
<div class="mini rn">
<div><span class="none">no value</span>: the walk gives no value here.</div>
<div><span class="tag gap">eShop doesn't keep this</span> and other dashed tags: why there is no value. Full key at the bottom.</div>
<div><span class="inv">(invented)</span>: made up for the walk, since eShop has no real incident.</div>
</div>

<div id="out"></div>

<section class="card key" id="key">
<h2>Key</h2>
<ul>
<li class="rn"><span class="verdict holds">holds</span> <span class="verdict partly">partly</span> <span class="verdict breaks">breaks</span> <span class="verdict other">deferred</span> The walk's verdict for this triage step in eShop: the step works, works in part, or cannot be done; deferred means the walk put it off to a later triage step.</li>
<li>Each screen opens with a short note: when you are on it (your triage step is highlighted), what it helps you decide, how to read it and where you go next. "Why it is laid out this way" says which established form it follows.</li>
<li>Each screen is laid out for its job (orient, assess, locate, investigate, decide, communicate), in sections; each section's heading says what it answers.</li>
<li>Each field reads in two lines. First, what it belongs to: its kind, its code in small type, and its name, for example <b>Stage</b> <span class="code">ST3</span>: Ship the order. Second, the field and its value.<span class="rn"> Tap "model name" for the field's name in the data model and what it means.</span></li>
<li>In the text, a code is always shown with its kind before it and its name after it, for example Measure <span class="code">M14</span> <span class="nm">Paid orders waiting to ship, and the oldest's age</span>.</li>
<li><b>One click away</b>: more fields of the same things, opened on request.</li>
<li class="ro"><span class="none">not known</span> The walk has no value for this field.</li>
<li class="ro"><span class="gm">&#9671;</span> eShop holds no source for this field. Turn on review notes for the reason.</li>
<li class="rn">No tag: eShop holds this, or it is worked out from what eShop holds.</li>
<li class="rn"><span class="tag gap">eShop doesn't keep this</span> eShop has nowhere to keep this field. Any text is what the walk worked out by hand.</li>
<li class="rn"><span class="tag gap">eShop has a place for it, left empty</span> No one has stated it.</li>
<li class="rn"><span class="tag gap">proposed, no source in eShop</span> The value is a proposal.</li>
<li class="rn"><span class="tag gap">kept outside eShop</span> Kept in an incident tool, telemetry or a database, not in the model's store.</li>
<li class="rn"><span class="tag gap">no mapping row for this walk</span> This walk has no row for this field in the eShop mapping.</li>
<li class="rn"><span class="tag from">status from the model review, no value for this walk</span> The model review set this field's status; the walk gives no value for it.</li>
<li class="rn"><span class="none">no value</span> The walk gives no value for this field.</li>
<li class="rn"><span class="inv">(invented)</span> Invented for the walk: eShop has no real incident, so the walk made this value up.</li>
<li><span class="tag rec">recorded here</span> This triage step writes the field, not only reads it. Shown in full.</li>
<li>The incident so far is the running record, shown folded with every triage step.</li>
<li class="rn">The walks' extra competency questions (written "Also Q-..." in the walk files) are left out; the method's question is shown.</li>
</ul>
</section>
</main>
<div id="def" hidden></div>
<script id="data" type="application/json">__DATA__</script>
<script>
const D = JSON.parse(document.getElementById('data').textContent);
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const TOK = /\u27e6([^\u27e7]*)\u27e7/g;
const codeHtml = (kind, code, name) => esc(kind) + ' <span class="code">' + esc(code) + '</span> <span class="nm">' + esc(name) + '</span>';
function mark(s) {
  const toks = [];
  let t = String(s).replace(TOK, (m, body) => { toks.push(body.split('\u241f')); return '\u0001' + (toks.length - 1) + '\u0001'; });
  t = esc(t);
  // "(inv)" alone is review detail; a parenthesis that says more keeps its words, marked.
  t = t.replace(/ ?\(inv\)/g, m => '<span class="inv rn">' + m.replace('inv', 'invented') + '</span>');
  t = t.replace(/\([^()]*\binv\b[^()]*\)/g, m => '<span class="inv">' + m.replace(/\binv\b/g, 'invented') + '</span>');
  t = t.replace(/(^|[^>\w])inv\b(?![^<]*<\/span>)/g, (m, p) => p + '<span class="inv">invented</span>');
  return t.replace(/\u0001(\d+)\u0001/g, (m, i) => codeHtml(...toks[+i]));
}
const term = (label, t) => t && D.glossary[t] ? '<button type="button" class="term" data-t="' + esc(t) + '">' + esc(label) + '</button>' : esc(label);
const vclass = v => ['holds','partly','breaks'].includes(v) ? v : 'other';
const NK = '<span class="none ro">not known</span><span class="none rn">no value</span>';

const walkSel = $('#walk'), stepSel = $('#step'), notesBox = $('#notes');
for (const n of Object.keys(D.walks).sort()) walkSel.add(new Option(D.walks[n].label ? D.walks[n].label : 'Walk ' + n + ': ' + D.walks[n].way_in.replace(TOK, (m, b) => { const [k, c, nm] = b.split('\u241f'); return k + ' ' + c + ' ' + nm; }), n));
for (const s of D.steps) stepSel.add(new Option(s.id + '. ' + s.name, s.id));
$('#wordlist').innerHTML = Object.entries(D.glossary).map(([t, g]) => '<dt>' + esc(t) + '</dt><dd>' + mark(g.d) + (g.e ? ' <i>eShop: ' + mark(g.e) + '</i>' : '') + '</dd>').join('');

function line1(k) {
  let h = '<b>' + term(k.k, k.t) + '</b>';
  if (k.items.length) h += ' ' + k.items.map(i => '<span class="code">' + esc(i.c) + '</span>: ' + esc(i.n)).join('; ') + (k.more ? ' and ' + k.more + ' more' : '');
  return '<div class="thing">' + h + '</div>';
}

const ownId = f => f.a.endsWith('.id') && !f.v && !f.rec;
const isId = a => { const f = a.split('.')[1]; return f === 'id' || f.endsWith('_id'); };

function rowsOf(g) {
  // The row's heading names the thing: an id, or a field that only repeats it, gets no row of its own.
  const keep = g.filter(f => f.rec || !(f.same || (isId(f.a) && !f.v && (!f.gap || ownId(f)))));
  const out = [], merged = new Map();
  for (const f of keep) {
    if (!f.v && !f.same && !f.rec) {
      const key = f.gap + '|' + f.nowalk;
      if (merged.has(key)) { merged.get(key).push(f); continue; }
      const grp = [f]; merged.set(key, grp); out.push(grp);
    } else out.push([f]);
  }
  return out;
}

// One block per failure mode: a value that names several modes, each followed by a colon, is split at each code (Kepner-Tregoe: one row per possible cause).
const FMSPLIT = /(?:^|; )\u27e6Failure mode\u241f(FM\d+)\u241f([^\u27e7]*)\u27e7: /g;
const FMORDER = ['FailureMode.test', 'FailureMode.seen', 'FailureMode.expected', 'FailureMode.hop', 'FailureMode.remedy_id'];
function explodeFM(items) {
  const out = [];
  for (const f of items) {
    const ms = f.a.startsWith('FailureMode.') && f.v ? [...f.v.matchAll(FMSPLIT)] : [];
    if (!ms.length || ms[0].index !== 0) { out.push(f); continue; }
    ms.forEach((m, i) => {
      const end = i + 1 < ms.length ? ms[i + 1].index : f.v.length;
      out.push(Object.assign({}, f, {v: f.v.slice(m.index + m[0].length, end), same: false, k: {k: f.k.k, t: f.k.t, e: f.k.e, items: [{c: m[1], n: m[2]}], more: 0}}));
    });
  }
  return out;
}

function fieldList(items) {
  const groups = new Map();
  for (const f of explodeFM(items)) {
    const key = JSON.stringify([f.k.k, f.k.items, f.k.more]);
    if (!groups.has(key)) groups.set(key, []);
    groups.get(key).push(f);
  }
  const lis = [];
  for (const g0 of groups.values()) {
    const g = g0.slice().sort((a, b) => FMORDER.indexOf(a.a) - FMORDER.indexOf(b.a));
    const rows = rowsOf(g), unnamed = g.find(f => ownId(f) && f.gap);
    if (!rows.length && !g[0].k.items.length && !unnamed) continue;
    const top = unnamed ? '<div class="thing"><b>' + term(g[0].k.k, g[0].k.t) + '</b> <span class="none">none named</span></div><div>' + tagsOf(unnamed) + '</div>' + techOf([unnamed]) : line1(g[0].k);
    lis.push('<li>' + top + rows.map(r => r.length === 1 ? fieldBody(r[0]) : emptyBody(r)).join('') + '</li>');
  }
  return lis.length ? '<ul class="fields">' + lis.join('') + '</ul>' : '';
}

function tagsOf(f) {
  const t = (f.gap ? '<span class="tag gap">' + esc(f.gap) + '</span>' : '') +
    (f.nowalk ? '<span class="tag from">status from the model review, no value for this walk</span>' : '');
  return (t ? '<span class="rn">' + t + '</span>' : '') + (f.rec ? '<span class="tag rec">recorded here</span>' : '');
}
const gm = f => f.gap ? '<span class="gm ro" title="eShop holds no source for this">&#9671;</span>' : '';

function techOf(fs) {
  return '<details class="tech rn"><summary>model name</summary>' + fs.map(f => '<div><span class="raw">' + esc(f.a) + '</span> <span class="techtext">' + mark(f.m) + '</span></div>').join('') + '</details>';
}

function emptyBody(fs) {
  const tags = tagsOf(fs[0]);
  return '<div class="fld"><div class="val"><span class="fl">' + esc(fs.map(f => f.l.replace(/\?$/, '')).join(', ')) + ':</span> ' + NK + gm(fs[0]) + '</div>' +
    (tags ? '<div>' + tags + '</div>' : '') + techOf(fs) + '</div>';
}

function fieldBody(f) {
    const tags = tagsOf(f);
    const label = '<span class="fl">' + esc(f.l) + (f.l.endsWith('?') ? '' : ':') + '</span> ';
    const val = f.v ? '<div class="val' + (f.rec ? '' : ' clamp') + '">' + label + mark(f.v) + gm(f) + '</div>'
                    : f.same ? '<div class="val">' + label + '<span class="none">the one named above</span></div>'
                    : '<div class="val">' + label + NK + gm(f) + '</div>';
    return '<div class="fld">' + val + (tags ? '<div>' + tags + '</div>' : '') + techOf([f]) + '</div>';
}

function clickList(v) {
  const body = fieldList(v.click);
  return body ? '<details><summary>One click away (' + v.click.length + (v.click.length === 1 ? ' field' : ' fields') + ')</summary>' + body + '</details>' : '';
}

// A tabletop's drawing and sentence are kept per triage step, as play stood then; a walk's are one per walk.
const gk = (o, n) => o[n + '|' + stepSel.value] ? n + '|' + stepSel.value : n;
const isTT = n => !!D.walks[n].label;

function stmtHtml(n) {
  const segs = D.stmt[gk(D.stmt, n)].map(([k, t]) => k === 't' ? esc(t) : k === 'v' ? '<b>' + mark(t) + '</b>' : '<span class="nk">' + esc(t) + '</span>').join('');
  return '<div class="stmt"><div class="k">The sentence to send</div><p>' + segs + '</p>' +
    '<p class="note">In the shape the impact statement standard gives. <span class="nk">not known</span> marks a slot this walk does not fill. The model has no field yet for the cause, the business consequence per category or the next update time. The fields below are the evidence for it.</p>' +
    chkHtml(n) + '</div>';
}

function chkHtml(n) {
  const items = D.chk[gk(D.chk, n)] || [];
  return '<div class="k">Before sending: every element the standard asks for</div><ul class="chk">' +
    items.map(([label, v, ask]) => '<li><b>' + esc(label) + ':</b> ' + (v ? mark(v) : '<span class="nk">' + esc(ask) + '</span>') + '</li>').join('') + '</ul>';
}

function sectionsHtml(v, extra, sid, n) {
  const byA = new Map(v.face.map(f => [f.a, f]));
  const secs = [];
  (D.layouts[v.id] || []).forEach((sec, i) => {
    let items = sec.f.map(a => byA.get(a)).filter(Boolean);
    const add = extra && sec.f.includes('IncidentEntry.says') ? extra : '';
    // The list of earlier answers is the running record's entries: do not show its fields again as empty rows.
    if (add) items = items.filter(f => !f.a.startsWith('IncidentEntry.'));
    const pre = v.id === 'V7' && i === 0 ? stmtHtml(n) : '';
    const body = pre + add + fieldList(items);
    if (body) secs.push({id: 'sec-' + v.id + '-' + i, s: sec.s, h: '<h3>' + mark(sec.s) + '</h3><p class="secq">' + mark(sec.q) + '</p>' + body});
  });
  const nav = secs.map(x => '<a href="javascript:void 0" data-go="' + x.id + '">' + mark(x.s) + '</a>').join(', then ');
  return intro(v.id, sid, nav) + why(v.id) + secs.map(x => '<div class="sec" id="' + x.id + '">' + x.h + '</div>').join('');
}

const stepLabel = s => 'triage step ' + esc(s.id) + ', ' + mark(s.name);
const stop = h => /[.?]$/.test(h.replace(/<[^>]*>/g, '')) ? h : h + '.';

function nextStep(sid) {
  const i = D.steps.findIndex(s => s.id === sid);
  if (D.steps[i].standing) return '';
  const n = D.steps.slice(i + 1).find(s => !s.standing);
  return n ? ' Then ' + stop(stepLabel(n)) : ' Then method part 3, stopping the harm, which has no triage steps yet.';
}

function intro(id, sid, nav) {
  const m = D.views[id], cur = D.steps.find(s => s.id === sid);
  const here = m.steps.length === D.steps.length
    ? 'at every triage step: it keeps the running record. You are at <mark>' + stop(stepLabel(cur)) + '</mark>'
    : m.steps.map(x => D.steps.find(s => s.id === x)).filter(Boolean).map(s => s.id === sid ? '<mark>' + stepLabel(s) + '</mark>' : stepLabel(s)).join('; ');
  const next = cur.next ? stop(mark(cur.next)) : '';
  const decides = id === 'V0' ? esc(D.v0_decides) : mark(cur.produces);
  return '<div class="intro">' +
    '<div><b>You\'re here when:</b> ' + stop(here) + '</div>' +
    '<div><b>It helps you decide:</b> ' + stop(decides) + '</div>' +
    '<div><b>How to read it:</b> ' + (nav ? 'top down: ' + nav + '. ' : '') +
    '<span class="ro"><span class="none">not known</span> means the walk has no value.</span>' +
    '<span class="rn">A <span class="tag gap">dashed tag</span> says why a field has no value; <span class="inv">(invented)</span> marks a value the walk made up.</span></div>' +
    (id === 'V0' ? '' : '<div><b>Next:</b> ' + next + nextStep(sid) + '</div>') + '</div>';
}

function why(id) {
  const m = D.views[id], secs = D.layouts[id] || [];
  return '<details class="why"><summary>Why it is laid out this way</summary><p>Its job: ' + esc(m.job) + '.' +
    (m.forms.length ? ' Laid out as ' + esc(m.forms.join(' and ')) + '.' : '') + '</p>' +
    (secs.length ? '<ol>' + secs.map(x => '<li><b>' + mark(x.s) + ':</b> ' + mark(x.why) + '</li>').join('') + '</ol>' : '') + '</details>';
}

// D1: where you are in the triage. Rows are the method parts; dots are triage steps; pills are standing checks.
function d1(sid, page, shownViews) {
  const done = new Set(page.earlier.map(e => e.step));
  const dot = s => {
    const st = s.id === sid ? 'cur' : done.has(s.id) ? 'done' : 'todo';
    return '<button type="button" class="dot ' + st + (s.standing ? ' pill' : '') + '" data-step="' + esc(s.id) + '" title="' + esc(s.id + ': ' + s.name.replace(' (standing check)', '')) + '">' +
      (s.standing ? '<i>' + (st === 'done' ? '&#10003; ' : '') + esc(s.id) + '</i>' : '<i>' + (st === 'done' ? '&#10003;' : '') + '</i><small>' + esc(s.id) + '</small>') + '</button>';
  };
  const row = p => {
    const ss = D.steps.filter(s => s.part === p);
    return '<div class="d1row"><div class="d1lab">' + term('Method part', 'Method part') + ' ' + p + ': ' + esc(D.parts[p]) + '</div><div class="d1dots">' +
      ss.filter(s => !s.standing).map(dot).join('') + ss.filter(s => s.standing).map(dot).join('') + '</div></div>';
  };
  const cur = D.steps.find(s => s.id === sid);
  const chips = (D.views_of[sid] || []).map(id => shownViews.has(id)
    ? '<button type="button" class="chip" data-jump="' + esc(id) + '">' + esc(D.views[id].name) + '</button>'
    : '<span class="chip off">' + esc(D.views[id].name) + '</span>').join('');
  return '<div class="fig"><p class="ft">Where you are in the triage</p>' + row('1') + row('2') +
    '<div class="d1row grey"><span class="d1lab">' + term('Method part', 'Method part') + ' 3: ' + esc(D.parts['3']) + ': no triage steps yet</span></div>' +
    '<div class="chips"><span>Screens for ' + term('triage step', 'Triage step') + ' ' + esc(cur.id) + ':</span>' + chips + '</div>' +
    '<div class="fkey"><span><b style="color:var(--here)">&#9679;</b> you are here</span><span><b style="color:var(--hold)">&#10003;</b> answered earlier in this walk</span><span>&#9675; not reached</span>' +
    '<span>dashed pill: a ' + term('standing check', 'Standing check') + ', taken at any triage step</span><span>grey row: a method part with no triage steps yet</span>' +
    '<span>chip: a screen below; tap to jump (grey: nothing on it for this way in)</span><span>tap a dot to go to that triage step</span></div></div>';
}

// D2: where on the flow. The flow by name; its stages in order, the current one filled; its flow steps; the components that carry them.
function d2unplaced(fl) {
  const one = f => {
    const rows = f.stages.length ? '<div class="srows">' + f.stages.map(s => '<div class="srow"><div class="seg"><span class="code">' + esc(s.c) + '</span> ' + esc(s.n) + '</div><div class="ticks">' +
      s.steps.map(t => '<div class="tick" title="' + esc(t.c + ' ' + t.n) + '">' + esc(t.c) + '</div>').join('') + '</div></div>').join('') + '</div>'
      : '<div class="none">no stages mapped</div>';
    const comps = f.comps.map(c => '<span class="comp unk"><span class="code">' + esc(c.c) + '</span> ' + esc(c.n) + ' <span class="sub">flow step ' + esc(c.steps.join(', ')) + '</span></span>').join('');
    return '<div class="d2flow"><span class="code">' + esc(f.c) + '</span> <b>' + esc(f.n) + '</b><div class="sub">starts: ' + mark(f.from) + ' &rarr; ends: ' + mark(f.to) + '</div></div>' + rows +
      (f.stages.length ? '<div class="d2lab">' + term('Components', 'Component') + ' that carry its flow steps</div><div>' + (comps || '<span class="none">none named</span>') + '</div>' : '');
  };
  return '<div class="fig"><p class="ft">Where on the flow: nothing placed yet</p>' +
    '<div class="d2lab">Every ' + term('flow', 'Flow') + ' the register holds, with its ' + term('stages', 'Stage') + ' in order and each stage&rsquo;s ' + term('flow steps', 'Flow step') + '. Place the incident against these.</div>' +
    fl.map(one).join('') +
    '<div class="fkey"><span>nothing placed yet: no stage or flow step is filled</span><span>wide box: a stage, top to bottom in order</span><span>small numbered box beside it: one of that stage&rsquo;s flow steps</span>' +
    '<span>rounded chip: a component, with the flow steps it carries</span><span>dotted outline: who runs it is not read until a part is placed</span></div></div>';
}

function d2(n) {
  const g = D.d2[gk(D.d2, n)];
  if (g && g.unplaced) return d2unplaced(g.unplaced);
  if (!g || !g.c) return '';
  if (!g.stages.length) return '<div class="fig"><p class="ft">Where on the flow</p><div class="d2flow">' + term('Flow', 'Flow') + ' <span class="code">' + esc(g.c) + '</span> ' + esc(g.n) + ': no stages mapped</div></div>';
  const rows = g.stages.map(s => '<div class="srow"><div class="seg' + (s.cur ? ' cur' : '') + '"><span class="code">' + esc(s.c) + '</span> ' + esc(s.n) + '</div><div class="ticks">' +
    s.steps.map(t => '<div class="tick' + (t.on ? ' on' : '') + '" title="' + esc(t.c + ' ' + t.n) + '">' + esc(t.c) + '</div>').join('') + '</div></div>').join('');
  const here = g.stages.filter(s => s.cur);
  const list = here.map(s => '<li><span class="code">' + esc(s.c) + '</span> ' + esc(s.n) + ':</li>' + s.steps.map(t => '<li>&nbsp;&nbsp;' + (t.on ? '<b>' + esc(t.c) + ' ' + esc(t.n) + '</b>' : esc(t.c) + ' ' + esc(t.n)) + '</li>').join('')).join('');
  const comps = g.comps.map(c => '<span class="comp ' + (c.run === 'third' ? 'third' : c.run === '?' ? 'unk' : 'we') + '"><span class="code">' + esc(c.c) + '</span> ' + esc(c.n) +
    (c.run === '?' ? ' <span class="q2">?</span>' : '') + ' <span class="sub">flow step ' + esc(c.steps.join(', ')) + '</span>' + (c.inv ? '<span class="inv rn"> (invented)</span>' : '') + '</span>').join('');
  return '<div class="fig"><p class="ft">Where on the flow</p>' +
    '<div class="d2lab">' + term('Flow', 'Flow') + '</div><div class="d2flow"><span class="code">' + esc(g.c) + '</span> <b>' + esc(g.n) + '</b><div class="sub">starts: ' + esc(g.from) + ' &rarr; ends: ' + esc(g.to) + '</div></div>' +
    '<div class="d2lab">' + term('Stages', 'Stage') + ', in order, each with its ' + term('flow steps', 'Flow step') + '</div><div class="srows">' + rows + '</div>' +
    '<div class="d2lab">The flow steps of the filled stage</div><ul class="d2steps">' + list + '</ul>' +
    '<div class="d2lab">' + term('Components', 'Component') + ' that carry the filled flow steps</div><div>' + (comps || '<span class="none">none named</span>') + '</div>' +
    '<div class="fkey"><span>wide box: a stage, top to bottom in order</span><span>small numbered box beside it: one of that stage&rsquo;s flow steps</span><span><b style="color:var(--here)">&#9632;</b> filled: where this incident sits</span>' +
    '<span>rounded chip: a component</span><span>solid outline: run by us</span><span>dashed outline: run by a third party</span><span>dotted outline with <b style="color:var(--brk)">?</b>: who runs it is not known</span></div></div>';
}

function d2mini(n) {
  const g = D.d2[gk(D.d2, n)];
  if (!g || !g.stages.length) return '';
  const i = g.stages.findIndex(s => s.cur);
  const at = i < 0 ? 'no stage placed yet' : 'stage ' + (i + 1) + ' of ' + g.stages.length + ': <span class="code">' + esc(g.stages[i].c) + '</span> ' + esc(g.stages[i].n);
  return '<div class="d2mini"><span>Flow <span class="code">' + esc(g.c) + '</span> ' + esc(g.n) + ' &middot; ' + at + '</span></div>';
}

function v0Card(v, page, sid, n) {
  const meta = D.views[v.id], all = v.face.concat(v.click);
  const val = a => { const f = all.find(f => f.a === a); return f && f.v ? mark(f.v) : '<span class="none">not known</span>'; };
  const last = page.earlier[page.earlier.length - 1];
  const sum = 'Status: ' + val('Incident.status') + ' &middot; priority: ' + val('Priority.value') + ' &middot; came in: ' + mark(D.walks[n].came || D.walks[n].way_in) +
    ' &middot; last answer: ' + (last ? 'triage step ' + esc(last.step) + ', ' + mark(last.name) : 'none yet') + '. Tap to open.';
  let h = '<section class="card v0" data-view="V0"><details><summary><h2>' + esc(meta.name) + '</h2><span class="sub">' + sum + '</span>' + d2mini(n) + '</summary>' +
    '<p class="vq">' + mark(meta.task) + '</p>';
  const earlier = page.earlier.length ? '<p class="note">' + (isTT(n) ? 'What the responder recorded and was handed at the earlier triage steps, from the play log.' : 'eShop has nowhere to keep this; these are the walk\'s own answers at the earlier triage steps.') + '</p><ol class="earlier">' +
    page.earlier.map(e => '<li><b>Triage step ' + esc(e.step) + ', ' + esc(e.name) + ':</b> ' + mark(e.sees) + '</li>').join('') + '</ol>' : '';
  return h + sectionsHtml(v, earlier, sid, n) + clickList(v) + '</details></section>';
}

// The supervisor report: what to read after each triage step; the screens below are the drill-down.
function supCard(page, sid) {
  if (!page.sup) return '';
  const list = (xs, none, cls) => '<dd' + (cls && xs.length ? ' class="' + cls + '"' : '') + '>' + (!xs.length ? '<span class="none">' + none + '</span>'
    : xs.length === 1 ? mark(xs[0]) : '<ul>' + xs.map(x => '<li>' + mark(x) + '</li>').join('') + '</ul>') + '</dd>';
  const body = e => '<dl class="sup"><dt>Concluded</dt>' + list(e.concl, 'nothing concluded') +
    '<dt>Evidence</dt>' + list(e.ev, 'none cited') + '<dt>How sure</dt>' + list(e.sure, 'not stated by the responder') +
    '<dt>Not known</dt>' + list(e.unknown, 'none stated') + '<dt>Decision points for you</dt>' + list(e.decide, 'none raised', 'ask') + '</dl>';
  const head = e => 'Triage step ' + esc(e.step) + ', ' + mark(e.name);
  const cur = page.sup.find(e => e.cur), rest = page.sup.filter(e => !e.cur).reverse();
  return '<section class="card sup"><h2>Supervisor report</h2>' +
    '<p class="moves"><b>Read this after each triage step, then choose: continue, question, redirect or stop.</b> The screens below are the drill-down.</p>' +
    (cur ? '<h3>' + head(cur) + ' (this step)</h3>' + body(cur) : '<p class="empty">Nothing recorded at triage step ' + esc(sid) + ' yet.</p>') +
    (rest.length ? '<p class="note">Earlier triage steps, latest first:</p>' : '') +
    rest.map(e => '<details><summary>' + head(e) + '</summary>' + body(e) + '</details>').join('') +
    '<p class="note">Drawn from the responder\'s entries in the running record and the readings it was handed, in the order it reached the triage steps. A part its entry does not state reads so; nothing is added.</p></section>';
}

const D2_VIEWS = new Set(['V2a', 'V2b', 'V3']);
function viewCard(v, sid, n) {
  const meta = D.views[v.id];
  return '<section class="card" data-view="' + esc(v.id) + '"><h2>' + esc(meta.name) + '</h2><p class="vq">' + mark(meta.task) + '</p>' +
    (D2_VIEWS.has(v.id) ? d2(n) : '') + sectionsHtml(v, '', sid, n) + clickList(v) + '</section>';
}

function render() {
  const n = walkSel.value, sid = stepSel.value, notes = notesBox.checked;
  document.body.classList.toggle('notes', notes);
  location.replace('#w=' + n + '&s=' + encodeURIComponent(sid) + (notes ? '&n=1' : ''));
  const step = D.steps.find(s => s.id === sid), page = D.pages[n + '|' + sid], w = page.walk;
  const rest = page.views.filter(v => v.id !== 'V0');
  const opened = rest.filter(v => v.face.length), notOpened = rest.filter(v => !v.face.length);
  const shown = new Set(opened.map(v => v.id).concat(page.views.some(v => v.id === 'V0') ? ['V0'] : []));
  const wname = isTT(n) ? esc(D.walks[n].label) + ': ' + term('way in', 'Way in') + ' ' + mark(D.walks[n].way_in)
                        : term('Walk', 'Walk') + ' ' + esc(n) + ': ' + mark(D.walks[n].way_in);
  let h = '<section class="card step"><p class="walkname">' + wname + '</p>' + d1(sid, page, shown) +
    '<h2>' + term('Triage step', 'Triage step') + ' ' + esc(sid) + ': ' + mark(step.name) + '</h2><p class="q">' + mark(step.question) + '</p>';
  if (w) {
    h += '<div class="row rn"><div class="k">Verdict in eShop</div><span class="verdict ' + vclass(w.verdict) + '">' + esc(w.verdict) + '</span></div>' +
      '<div class="row"><div class="k">What the responder sees</div><div class="val">' + mark(w.sees) + '</div></div>' +
      '<details><summary>The walk\'s full note</summary><div class="val">' + mark(w.value) + '</div>' +
      (w.breaks && w.breaks !== '-' ? '<div class="row rn"><div class="k">Where the gaps belong</div><div class="val">' + mark(w.breaks) + '</div></div>' : '') +
      '</details>';
  } else if (page.tt) {
    h += page.tt.length ? '<div class="row"><div class="k">Recorded at this triage step</div><ul class="fields">' +
      page.tt.map(r => '<li><div class="val"><span class="fl">' + esc(r.f) + ':</span> ' + mark(r.v) + '</div><div class="note">from ' + esc(r.src) + '</div></li>').join('') + '</ul></div>'
      : '<p class="empty">Nothing recorded at this triage step yet. The screens below show what the arrival, the scenario\'s facts and the eShop register give at this point of play.</p>';
  } else h += '<p class="empty">This walk has no row for this triage step.</p>';
  h += '</section>';
  h += supCard(page, sid);
  const v0 = page.views.find(v => v.id === 'V0');
  if (v0) h += v0Card(v0, page, sid, n);
  h += opened.map(v => viewCard(v, sid, n)).join('');
  if (notOpened.length) h += '<p class="empty">Nothing on the screen for this way in: ' + notOpened.map(v => mark(D.views[v.id].name)).join(', ') + '.</p>';
  $('#out').innerHTML = h;
  document.querySelectorAll('a[data-go]').forEach(a => a.onclick = () => document.getElementById(a.dataset.go).scrollIntoView({behavior: 'smooth'}));
  document.querySelectorAll('[data-jump]').forEach(b => b.onclick = () => {
    const c = document.querySelector('[data-view="' + b.dataset.jump + '"]');
    const d = c.querySelector(':scope>details'); if (d) d.open = true;
    c.scrollIntoView({behavior: 'smooth'});
  });
  document.querySelectorAll('.dot[data-step]').forEach(b => b.onclick = () => { stepSel.value = b.dataset.step; render(); });
  document.querySelectorAll('.val.clamp').forEach(el => {
    if (el.scrollHeight > el.clientHeight + 2) {
      const m = document.createElement('div'); m.className = 'more'; m.textContent = 'Show all';
      const t = () => { const c = el.classList.toggle('clamp'); m.textContent = c ? 'Show all' : 'Show less'; };
      m.onclick = t; el.onclick = t; el.after(m);
    } else el.classList.remove('clamp');
  });
}

// Tap a dotted word for its meaning, from the glossary.
const pop = $('#def');
document.addEventListener('click', e => {
  const b = e.target.closest('button.term');
  if (!b) { pop.hidden = true; return; }
  e.preventDefault(); e.stopPropagation();
  const g = D.glossary[b.dataset.t];
  pop.innerHTML = '<b>' + esc(b.dataset.t) + '</b>: ' + mark(g.d) + (g.e ? ' <i>eShop: ' + mark(g.e) + '</i>' : '');
  pop.hidden = false;
  const r = b.getBoundingClientRect();
  pop.style.left = Math.max(8, Math.min(r.left + scrollX, scrollX + document.documentElement.clientWidth - pop.offsetWidth - 8)) + 'px';
  pop.style.top = (r.bottom + scrollY + 6) + 'px';
}, true);

const p = new URLSearchParams(location.hash.slice(1));
if (p.get('w') && D.walks[p.get('w')]) walkSel.value = p.get('w');
if (p.get('s') && D.steps.some(s => s.id === p.get('s'))) stepSel.value = p.get('s');
notesBox.checked = p.get('n') === '1';
walkSel.onchange = stepSel.onchange = notesBox.onchange = render;
render();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
