"""Fill prep-slice.csv from the stage kit's example-eshop register; write prep-filled.csv beside it.

Run from this folder: python -I fill_prep.py
Every value is read from the register and cited by file, row (the file's line number, header = 1) and column.
A value the register cannot give is written "not held: <why>", never invented. Where a row of
../../model/triage-data-model-eshop.csv says where the field lives, its row number is cited too.
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
def find_register():
    """The stage kit's eShop worked example register. The environment variable ESHOP_REGISTER, if set, names its
    folder; otherwise it is .claude/skills/bfo-stage-kit/example-eshop under the nearest folder above this one that
    holds it (the repository root). prep-filled.csv is already filled, so this is needed only to refill it."""
    if os.environ.get("ESHOP_REGISTER"):
        return os.path.abspath(os.environ["ESHOP_REGISTER"])
    d = HERE
    while True:
        cand = os.path.join(d, ".claude", "skills", "bfo-stage-kit", "example-eshop")
        if os.path.isdir(cand) or os.path.dirname(d) == d:
            return cand
        d = os.path.dirname(d)


REG = find_register()
R = "example-eshop/"
MAP = "model/triage-data-model-eshop.csv"


def rows(name):
    with open(os.path.join(REG, name), newline="", encoding="utf-8") as f:
        return [(i, r) for i, r in enumerate(csv.DictReader(f), start=2)]


def by(name, key):
    return {r[key]: (i, r) for i, r in rows(name)}


subj = by("subjects.csv", "subject_id")
life = by("lifecycle.csv", "move_id")
steps = by("steps.csv", "step")
stages = by("stages.csv", "stage")
exps = by("expectations.csv", "expectation_id")
meas = by("measures.csv", "handle")
fms = by("failure-modes.csv", "mode_id")
rems = by("remedies.csv", "remedy")
part = rows("participation.csv")
impact_rows = rows("step-impact.csv")

PARTS = ["S02", "S05", "S06", "S07", "S08", "S09", "S12", "S13", "S15"]
MOVES = ["L01", "L02", "L03", "L04", "L05", "L06", "L07", "L08", "L09", "L10"]
FM_LIST = ("FM01 FM02 FM03 FM04 FM05 FM06 FM07 FM08 FM09 FM11 FM12 FM13 FM14 FM15 FM16 FM20 FM21 FM23 FM24 FM26 FM28 "
           "FM29 FM32 FM37 FM39 FM43 FM74 FM79 FM81 FM82 FM83").split()
MEAS = ("M01 M03 M10 M13 M23 M25 M26 M28 M29 M93 M300 M14 M108 M117 M64 M70 M71 M72 M111 M60 M62 M43 M42 M107 M50 M90 "
        "M91 M92 M80 M81").split()


def nm(s):
    return s + " " + subj[s][1]["name"]


def service_name():
    # No column holds it (map row 25). The register's own text names each container app.
    cites = {
        "S02": ("webapp", "subjects.csv row %d (repository: 'the AppHost builds it as webapp')" % subj["S02"][0]),
        "S05": ("ordering-api", "remedies.csv row %d (action: RM3 names ordering-api)" % rems["RM3"][0]),
        "S06": ("order-processor", "remedies.csv row %d (action: RM2 names order-processor)" % rems["RM2"][0]),
        "S07": ("catalog-api", "remedies.csv row %d (action: RM3 names catalog-api)" % rems["RM3"][0]),
        "S08": ("payment-processor", "remedies.csv row %d (action: RM3 names payment-processor)" % rems["RM3"][0]),
        "S09": ("basket-api", "measures.csv row 77 (counted_how: 'basket-api server spans')"),
        "S12": ("postgres (database orderingdb)", "subjects.csv row %d (repository: 'database orderingdb in the postgres container'); remedies.csv row %d (RM12 names the postgres container app)" % (subj["S12"][0], rems["RM12"][0])),
        "S13": ("postgres (database catalogdb)", "subjects.csv row %d (repository: 'database catalogdb in the same postgres container')" % subj["S13"][0]),
        "S15": ("eventbus", "remedies.csv row %d (RM12 names the eventbus container app)" % rems["RM12"][0]),
    }
    v = "; ".join(f"{nm(s)}: {cites[s][0]}" for s in PARTS)
    src = (f"{MAP}, row for Component.service_name, walk 01 says no column holds it; each name is read from register text: "
           + "; ".join(f"{s} {R}{cites[s][1]}" for s in PARTS))
    return v, src


def stage_of_step():
    return {k: r["stage"] for k, (i, r) in steps.items()}


def flows_served():
    so = stage_of_step()
    fl = {k: r["flow"] for k, (i, r) in stages.items()}
    out = {}
    for i, r in part:
        if r["subject_id"] in PARTS and r["step"] in so:
            out.setdefault(r["subject_id"], {}).setdefault(fl[so[r["step"]]], []).append(r["step"])
    return out


def serves_flows():
    fs = flows_served()
    v = "; ".join(f"{nm(s)}: " + ", ".join(f"{f} (flow steps {', '.join(sorted(set(st), key=int))})" for f, st in fs[s].items())
                  for s in PARTS)
    v += ". F2 to F4 have no stages, so no part can be placed on them from the register"
    return v, (f"derived ({MAP}, row for Component.serves_flows, walk 01): {R}participation.csv (subject_id, step) to {R}steps.csv stage to {R}stages.csv flow")


def cf_component():
    fs = flows_served()
    return ("; ".join(f"{nm(s)} on " + ", ".join(fs[s]) for s in PARTS),
            f"{MAP}, row for ComponentFlow.component_id, walk 01 says nothing holds ComponentFlow; the pairs are derived as for serves_flows: {R}participation.csv, steps.csv, stages.csv")


def cf_flow():
    fs = flows_served()
    return ("; ".join(f"{s}: " + ", ".join(fs[s]) for s in PARTS) + " (F1 Fulfilling a customer's order for every part)",
            f"{MAP}, row for ComponentFlow.flow_id, walk 01 says nothing holds it; derived from {R}participation.csv, steps.csv and stages.csv (flow F1)")


def move_step():
    so = {}
    for k, (i, r) in steps.items():
        for m in (x.strip() for x in r["source"].split(";") if re.fullmatch(r"L\d\d", x.strip())):
            so.setdefault(m, []).append((k, i))
    v = "; ".join(f"{m}: flow step " + ", ".join(k for k, i in so.get(m, [])) for m in MOVES)
    src = (f"{MAP}, rows for Move.step_id, walks 01 and 02 say no column holds it; read from the moves each row of {R}steps.csv cites in its source column, rows "
           + ", ".join(str(i) for m in MOVES for k, i in so.get(m, [])))
    return v, src


def move_recovery():
    v = "; ".join(f"{m}: " + (life[m][1]["recovery"] or "blank (no recovery stated)") for m in MOVES)
    return v, f"{R}lifecycle.csv recovery, rows " + ", ".join(str(life[m][0]) for m in MOVES)


def hop_ids():
    return ("not held: the register gives a hop no id; a hop is one item of a move's travels_by cell (for L03 to L07: poll, outbox, message, in-process, and their needs)",
            f"{MAP}, row for Hop.hop_id, walk 01; {R}lifecycle.csv travels_by, rows " + ", ".join(str(life[m][0]) for m in MOVES[2:7]))


def movehop_ids():
    seq = "; ".join(f"{m}: " + " then ".join(re.findall(r"(?:^|\); )([a-z-]+) \(", life[m][1]["travels_by"])) for m in MOVES[2:7])
    return ("not held: no hop id, so no MoveHop row. The order of the hop kinds is in the text: " + seq,
            f"{MAP}, row for MoveHop.hop_id, walk 01; {R}lifecycle.csv travels_by, rows " + ", ".join(str(life[m][0]) for m in MOVES[2:7]))


def state_ids():
    names = []
    for m in life.values():
        for s in (m[1]["from_state"], m[1]["to_state"]):
            if s and s != "(none)" and s not in names and m[1]["flow"] == "F1":
                names.append(s)
    return ("; ".join(names) + " (named within flow F1; no state id column)",
            f"{MAP}, row for State.id, walk 02; {R}lifecycle.csv from_state and to_state, rows 2-15")


def state_stage():
    return ("Submitted: ST1's exit and ST2's entry; AwaitingValidation: ST2; StockConfirmed: ST2; Paid: ST2's exit (by L06) and ST3's entry; "
            "Cancelled: ST2's exit (by L05, L07, L08, L09, L10); Shipped: ST3's exit and ST4's entry. Read from prose: no column holds it, "
            "so a state on a boundary has two readings",
            f"{MAP}, rows for State.stage_id, walks 02 and 03; {R}stages.csv entry and exit, rows " + ", ".join(str(stages[s][0]) for s in ("ST1", "ST2", "ST3", "ST4")))


def time_limit():
    i, r = stages["ST2"]
    return (r["bound_in_code"], f"{R}stages.csv row {i} bound_in_code (status: proposed; {MAP}, row for Stage.time_limit, walk 02)")


def exp_step():
    so = stage_of_step()
    out = []
    for e in ("e2", "e3"):
        st = exps[e][1]["stage"]
        out.append(f"{e} ({st}): flow steps " + ", ".join(k for k, s in so.items() if s == st))
    return ("; ".join(out) + ". Derived through the stage: the register ties an expectation to a stage, not to steps",
            f"{MAP}, row for Expectation.step_id, walk 01 says nothing holds it; {R}expectations.csv stage, rows {exps['e2'][0]}, {exps['e3'][0]}; {R}steps.csv stage")


def exp_col(col):
    return ("; ".join(f"{e} ({exps[e][1]['stage']}): {exps[e][1][col]}" for e in ("e2", "e3")),
            f"{R}expectations.csv {col}, rows {exps['e2'][0]}, {exps['e3'][0]}")


def impact(col):
    v = "; ".join(f"flow step {r['step']}: {r[col]}" for i, r in impact_rows if r["step"] in [str(n) for n in range(1, 10)])
    return v, f"{R}step-impact.csv {col}, rows " + ", ".join(str(i) for i, r in impact_rows if r["step"] in [str(n) for n in range(1, 10)])


def measure_step():
    parts, blank = [], []
    for h in MEAS:
        i, r = meas[h]
        if r["step"]:
            parts.append(f"{h}: flow step {r['step']}")
        elif r["stage"]:
            parts.append(f"{h}: none (stage {r['stage']})")
        else:
            parts.append(f"{h}: none (counted on {nm(r['subject_id'])})")
    return ("; ".join(parts) + ". Only M23, M25, M26, M28 and M29 name a flow step; the rest name a stage or a part",
            f"{R}measures.csv step, stage and subject_id, rows " + ", ".join(str(meas[h][0]) for h in MEAS))


def baseline():
    return ("not held: the register keeps no baseline and so no baseline's measure; world-facts.csv Baseline.method names the measures the scenario's baselines use (invented)",
            f"{MAP}, row for Baseline.measure_id, walk 01")


def fm(col, label):
    out = []
    for f in FM_LIST:
        i, r = fms[f]
        out.append(f"{f}: " + (r[col] or "blank"))
    return "; ".join(out), f"{R}failure-modes.csv {col}, rows " + ", ".join(str(fms[f][0]) for f in FM_LIST)


def needs_approval():
    used = sorted({fms[f][1]["remedy"] for f in FM_LIST if fms[f][1]["remedy"]}, key=lambda x: int(x[2:]))
    v = "; ".join(f"{x}: " + (rems[x][1]["needs_approval"] or "blank (not marked as needing approval)") for x in used)
    return v, f"{R}remedies.csv needs_approval, rows " + ", ".join(str(rems[x][0]) for x in used)


def op_kind():
    return ("S05 POST /api/orders: HTTP route; S07 GET /api/catalog/items/by: HTTP route; the integration-event handlers of S05, S07 and S08 "
            "(GracePeriodConfirmedIntegrationEvent, OrderStockConfirmedIntegrationEvent, OrderStockRejectedIntegrationEvent, OrderPaymentSucceededIntegrationEvent, "
            "OrderPaymentFailedIntegrationEvent; OrderStatusChangedToAwaitingValidationIntegrationEvent; OrderStatusChangedToStockConfirmedIntegrationEvent): message. "
            "Read from the form of the operation's name: no column holds the kind",
            f"{MAP}, row for Operation.operation_kind, walk 02; {R}participation.csv operation, rows 6, 7, 19, 22, 23, 27, 28, 32, 33, 36, 37")


def code_fn():
    return ("not held: no column holds the function name logs and traces report. The register's citations name the handler files only: "
            "CreateOrderCommandHandler.cs (flow step 1), OrderStatusChangedToAwaitingValidationIntegrationEventHandler.cs (flow step 4), "
            "OrderStatusChangedToStockConfirmedIntegrationEventHandler.cs (flow steps 6, 7)",
            f"{MAP}, row for Operation.code_function, walk 01; {R}steps.csv source, rows {steps['1'][0]}, {steps['4'][0]}, {steps['6'][0]}, {steps['7'][0]}")


FILL = {
    "Component.service_name": service_name,
    "Component.serves_flows": serves_flows,
    "ComponentFlow.component_id": cf_component,
    "ComponentFlow.flow_id": cf_flow,
    "ComponentFlow.position": lambda: ("not held: nothing in the register says whether a part sits upstream of, within or downstream of F1's span",
                                       f"{MAP}, row for ComponentFlow.position, walk 01"),
    "ComponentFlow.run_by": lambda: ("not held in the register (no column says who runs a part). world-facts.csv Component.is_third_party (invented) says every part in play is run by us, which gives 'we' for all nine",
                                     f"{MAP}, row for ComponentFlow.run_by, walk 01; world-facts.csv Component.is_third_party"),
    "Move.step_id": move_step,
    "Move.recovery": move_recovery,
    "Hop.hop_id": hop_ids,
    "MoveHop.hop_id": movehop_ids,
    "State.id": state_ids,
    "State.stage_id": state_stage,
    "Stage.time_limit": time_limit,
    "Expectation.step_id": exp_step,
    "Expectation.party": lambda: exp_col("party"),
    "Expectation.satisfied_when": lambda: exp_col("satisfied_when"),
    "Step.impact_category": lambda: impact("impact_category"),
    "Step.impact_unit": lambda: impact("unit"),
    "Measure.step_id": measure_step,
    "Baseline.measure_id": baseline,
    "FailureMode.test": lambda: fm("test", "test"),
    "FailureMode.expected": lambda: fm("expected", "expected"),
    "FailureMode.seen": lambda: fm("seen", "seen"),
    "FailureMode.remedy_id": lambda: fm("remedy", "remedy"),
    "Remedy.needs_approval": needs_approval,
    "Operation.operation_kind": op_kind,
    "Operation.code_function": code_fn,
    "ImpactStatement.fault_locus": lambda: ("not held: computed in play, from the part step 2.6 locates (ComponentFlow.position and run_by)", f"{MAP}, row for ImpactStatement.fault_locus, walk 01"),
    "ImpactStatement.breadth_and_trend": lambda: ("not held: computed in play, from the part step 2.6 locates and successive readings", f"{MAP}, row for ImpactStatement.breadth_and_trend, walk 01"),
}


def main():
    with open(os.path.join(HERE, "prep-slice.csv"), newline="", encoding="utf-8") as f:
        slice_rows = list(csv.DictReader(f))
    out = []
    for r in slice_rows:
        v, src = FILL[r["field"]]()
        out.append({**r, "value": v, "source": src})
    with open(os.path.join(HERE, "prep-filled.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(slice_rows[0].keys()) + ["value", "source"], lineterminator="\n")
        w.writeheader()
        w.writerows(out)
    held = sum(not o["value"].startswith("not held") for o in out)
    print(f"wrote prep-filled.csv: {len(out)} rows, {held} filled, {len(out) - held} not held")


if __name__ == "__main__":
    main()
