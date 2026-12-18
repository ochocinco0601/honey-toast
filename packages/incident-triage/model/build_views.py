"""Write the external views of the triage method: views.csv, view-steps.csv, view-fields.csv, view-shows.csv and
view-ways-in.csv.

Usage: python -I build_views.py      Standard library only. Check the result with check_views.py, which also rebuilds
the files in memory (build()) and fails if they differ from what is on disk.

The rules (VIEWS-README.md states them for a reader):
- fed_by, all a view can reach: every model attribute (triage-data-model.csv) whose entity the view shows and that a
  step the view serves uses (its used_by_steps), names (a walk row's data_needed) or records (WRITES), plus EXTRA.
  An attribute marked "every step" is fed to V0 only, the running record shown beside every step.
- Tiers, per view and step (view-fields.csv), over the fed_by attributes that step uses, names or records:
  face (on the screen): a walk row for that step names it in data_needed (an entry A>B names the attribute that says
  which B: related_ids), or the step records it. On V0 the face is also the fixed header and timeline (V0_FACE), and
  on V7 at step 8 the statement itself (V7_FACE); a named or recorded attribute goes on V0's face only when no other
  view of the step has it. Face rows carry the walks that name them, so a way in's panels show only when it applies.
  link: a reference (a foreign key, or an identifier: id, *_id, *_key) not on the face. Keys are not content.
  one click: the rest.
- Gaps, per fed_by attribute, by kind, from the eShop mapping's walk rows (close rows only where no walk maps it,
  marked "(no walk)"): no store (missing, not emitted), not stated (blank in eShop), proposed only (exists
  (proposed)). "(some walks)" where only some walks' rows say so."""
import csv
import io
import pathlib
from collections import defaultdict

HERE = pathlib.Path(__file__).resolve().parent
WALKS = {"walk 01": ("walk-01-monitor-component.csv", "A monitor reports it"),
         "walk 02": ("walk-02-flow-health.csv", "Someone asks for the health of a flow"),
         "walk 03": ("walk-03-party-reports.csv", "An affected party reports it"),
         "walk 04": ("walk-04-business-check.csv", "A business check finds mismatches after the fact"),
         "walk 05": ("walk-05-dependency-notice.csv", "A supplier, partner or dependency gives notice")}
GAP_KINDS = {"no store": ("missing", "not emitted"), "not stated": ("blank",), "proposed only": ("exists (proposed)",)}
EVERY = "every step"
ALL_STEPS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "S",
             "2.0", "2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.A", "2.S"]

# view_id, name, task, steps, entities, extra attributes, reuses, prior_art
VIEWS = [
    ("V0", "The incident so far",
     "Where does the incident stand, what has each step concluded, and what has happened, in order?",
     ALL_STEPS,
     ["Incident", "IncidentEntry", "Arrival", "Priority", "IncidentRole", "Role", "Communication", "Party"],
     [],
     "none",
     "The incident page of incident.io, PagerDuty and FireHydrant: a header (status, severity, roles) and a timeline "
     "that every other panel hangs off [recalled]; ITIL incident record and its work notes [recalled]"),
    ("V1", "What came in",
     "What reached us, from whom, and is it already part of an incident?",
     ["0"],
     ["Incident", "Arrival", "Alert", "HealthQuestion", "Report", "BusinessCheck", "CheckFinding",
      "DependencyNotice", "NoticeComponent", "Party", "Subscription", "Item", "Case", "Component", "CI"],
     ["CheckFinding.check_id", "CheckFinding.sequence", "CheckFinding.item_id", "CheckFinding.case_key"],
     "none",
     "Alert detail and incident timeline of incident.io, PagerDuty and FireHydrant; a service desk ticket's intake form "
     "(ITIL) [recalled]"),
    ("V2a", "The flow",
     "Where on the flow is it, and what is counted on there?",
     ["0", "1"],
     ["Component", "CI", "Capability", "Operation", "OperationStep", "Step", "Stage", "Flow", "ComponentCall",
      "Measure", "MeasureObservation", "Expectation", "State", "Move", "Hop", "MoveHop", "MoveComponent",
      "OutcomeTerm", "Subscription", "Party", "BusinessCheck", "NoticeComponent"],
     [],
     "capability map views (the map of a capability: flows, stages, steps, parts and what they depend "
     "on)",
     "SLO views per user journey (SRE Workbook ch. 2) [recalled]; business process maps [recalled]"),
    ("V2b", "Where the fault sits",
     "Which part is broken, found level by level, and where does it sit against the flow and who runs it?",
     ["2.2", "2.4"],
     ["Component", "CI", "Operation", "OperationStep", "Step", "Stage", "Flow", "ComponentFlow", "ComponentCall",
      "Subject", "Measure", "MeasureObservation", "State", "Move", "Hop", "MoveHop", "MoveComponent", "Subscription",
      "Party", "BusinessCheck", "Case", "ImpactStatement"],
     [],
     "capability map views (the parts and what they depend on)",
     "Service maps in application performance tools (Datadog, for one) [recalled]; Google's level-by-level narrowing (Chan & Cooper "
     "2020) [recalled]"),
    ("V3", "The cases",
     "Are cases harmed, since when, how many and worth what, and will they clear by themselves?",
     ["0", "2", "3", "4", "5", "6", "2.0"],
     ["Case", "CaseEvent", "CaseLine", "IncidentCase", "IncidentCaseFinding", "Move", "State", "Stage", "Step", "Flow",
      "Expectation", "Baseline", "Measure", "MeasureObservation", "OutcomeTerm", "OutcomeComparison", "CheckFinding",
      "SubscriptionPost", "Subscription", "Alert", "Hop", "MoveHop", "MoveComponent", "ImpactStatement",
      "DependencyNotice", "BusinessCheck", "Item", "Incident", "Component", "ComponentCall", "Remedy"],
     [],
     "IMPACT-STATEMENT-FORM.md (affected, impacted, missing volume, baseline, figure basis)",
     "Process-mining case views: case list, variants, throughput time per activity (Celonis, ProM) [recalled]; "
     "SLO burn and error-budget panels (Datadog, Nobl9) [recalled]; queue depth and age-of-oldest panels "
     "[recalled]; Kepner-Tregoe IS / IS NOT for step 2.0 [recalled]"),
    ("V4", "What changed and what is known",
     "Is there a change, a known error, an open incident or a planned event that explains it?",
     ["0", "2", "2.1"],
     ["Change", "KnownError", "Component", "CI", "Move", "Remedy", "Expectation", "DependencyNotice",
      "CheckFinding", "ComponentCall", "MoveComponent", "Incident", "IncidentChange"],
     ["MeasureObservation.value", "Stage.expected_arrivals", "Baseline.method"],
     "none",
     "Change and deploy events on the incident timeline (PagerDuty Change Events, FireHydrant, incident.io); "
     "deployment markers on monitoring graphs (Datadog, for one) [recalled]"),
    ("V5", "Hypotheses and tests",
     "Which known failure mode explains which cases, where exactly is it, and what stops it?",
     ["2.3", "2.5", "2.6", "2.7", "2.A"],
     ["FailureMode", "KnownError", "Remedy", "Hop", "Measure", "MeasureObservation", "Incident", "IncidentCase",
      "Location", "Operation", "Problem", "IncidentProblem", "CI", "Component", "Change", "OutcomeComparison",
      "OutcomeTerm", "SubscriptionPost", "Item", "CheckFinding", "ImpactStatement", "Party", "Move", "MoveComponent",
      "IncidentChange", "ComponentParty"],
     [],
     "the stage kit's runbook per alert (bfo-stage-kit, RUNBOOK.html in each stage folder of one_canvas.py's output)",
     "Runbooks and runbook automation (PagerDuty Runbook Automation, Rundeck); incident.io and FireHydrant "
     "investigation notes; Kepner-Tregoe problem analysis (is / is not) [recalled]; ITIL problem record [recalled]"),
    ("V6", "Priority and people",
     "How urgent is it by the scheme, is it major, and who has to be pulled in?",
     ["7", "S", "2.S"],
     ["Incident", "Priority", "SeverityScheme", "ImpactStatement", "Component", "IncidentRole", "Role", "Party",
      "FailureMode", "State", "Subscription", "ComponentParty"],
     ["Role.name", "Role.duty"],
     "none",
     "The incident header of incident.io, PagerDuty and FireHydrant: severity, status, roles, responders, "
     "escalation policy [recalled]; ITIL priority matrix (impact x urgency) [recalled]"),
    ("V7", "The impact statement",
     "Who has been told what, and what do we tell the one who asked?",
     ["8"],
     ["ImpactStatement", "Communication", "Report", "HealthQuestion", "Party", "Expectation", "Case", "State",
      "FailureMode", "Component", "Incident", "Arrival", "DependencyNotice"],
     [],
     "IMPACT-STATEMENT-FORM.md (the elements, three forms and shape)",
     "Statuspage incident templates; PagerDuty and incident.io status updates; Datadog customer_impact fields "
     "[recalled]"),
]

# what each view promises, phrase by phrase, with the attributes that feed each; an empty list carries the reason
SHOWS = {
    "V0": [
        ("Status now: open, closed as an event, mitigated or resolved", ["Incident.status"], ""),
        ("How it came in, and every arrival since, with its time and sender",
         ["Incident.way_in", "Incident.opened_by", "Arrival.kind", "Arrival.arrived_at", "Arrival.party_id", "Party.name"], ""),
        ("Priority now", ["Priority.value"], ""),
        ("The roles filled and by whom", ["IncidentRole.role", "IncidentRole.party_id", "Party.name"], ""),
        ("Each step's answer as recorded, who gave it and when",
         ["IncidentEntry.method_step", "IncidentEntry.says", "IncidentEntry.by", "IncidentEntry.at"], ""),
        ("Each status change", ["IncidentEntry.kind", "IncidentEntry.status_after", "IncidentEntry.at"], ""),
        ("Who has been told, and when", ["Communication.audience", "Communication.sent_at"], ""),
    ],
    "V1": [
        ("An alert as received: its measure, service and function",
         ["Alert.measure_id", "Alert.service_name", "Alert.code_function"], ""),
        ("A health question: the flow asked about", ["HealthQuestion.flow_id"], ""),
        ("A report: the reporter's words and the case they name", ["Report.words", "Report.case_key"], ""),
        ("A check: what it compared, and each finding", ["BusinessCheck.what_compared", "CheckFinding.names"], ""),
        ("A notice: the sender's words, its reference, and the part it is matched to",
         ["DependencyNotice.words", "DependencyNotice.sender_reference", "NoticeComponent.component_id"], ""),
        ("Who it came from", ["Arrival.party_id", "Party.name"], ""),
        ("Whether it opened an incident or joined one", ["Arrival.incident_id", "Incident.opened_by"], ""),
        ("What technical staff looked at, and the change a suspected change names", [],
         "model gap: the two ways in with no subtype hold only Arrival's attributes"),
    ],
    "V2a": [
        ("The flow's stages and steps, with the steps the signal touches marked",
         ["Stage.id", "Step.id", "Step.stage_id", "OperationStep.step_id", "Move.step_id"], ""),
        ("The parts that perform each step, and their calls",
         ["OperationStep.component_id", "Operation.operation_name", "ComponentCall.caller_id", "ComponentCall.callee_id"], ""),
        ("The flow's edges: where cases start and end", ["Flow.starts_at", "Flow.ends_at"], ""),
        ("The expectation of the chosen stage: who counts on it, satisfied when, its bound or 'not stated'",
         ["Expectation.party_id", "Party.name", "Expectation.satisfied_when", "Expectation.objective", "Stage.time_limit"], ""),
    ],
    "V2b": [
        ("The path from the unhealthy stage down: moves, hops, calls and operations",
         ["Move.id", "MoveHop.sequence", "Hop.kind", "Hop.target", "Hop.caller_id", "Hop.callee_id",
          "Operation.operation_name", "Operation.operation_kind"], ""),
        ("Each stage's and each part's health now: healthy, unhealthy or not measured",
         ["Measure.stage_id", "Measure.subject_id", "MeasureObservation.value"], ""),
        ("The cases at the stage searched from, and their last state", ["Case.case_key", "Case.last_state"], ""),
        ("The flow's edges", ["Flow.starts_at", "Flow.ends_at"], ""),
        ("For each part, where it sits against the span: upstream, within or downstream", ["ComponentFlow.position"], ""),
        ("Who runs it: we, a third party or both",
         ["ComponentFlow.run_by", "Component.is_third_party", "Subscription.is_third_party", "Subscription.party_id"], ""),
        ("For each part, what it is: software, an outside endpoint or people", ["Component.kind"], ""),
        ("The fault's place, once known", ["ImpactStatement.fault_locus"], ""),
        ("The search path taken level by level", [],
         "kept as step 2.4's entries in the running record (V0), not on this view"),
    ],
    "V3": [
        ("For a report or check at step 0: the named case's state and the stage it is in",
         ["Case.last_state", "CaseEvent.state_after", "State.stage_id"], ""),
        ("The cases held in each state, and the oldest's age",
         ["MeasureObservation.value", "MeasureObservation.state_id", "Case.waiting_since"], ""),
        ("What the cases are judged against: the state that meets the expectation, and its bound",
         ["Expectation.satisfied_when", "Expectation.objective"], ""),
        ("Those past the stage's time limit", ["Stage.time_limit"], ""),
        ("Arrivals and failures against normal: the baseline and its method",
         ["Baseline.method", "Baseline.normal_failure_rate", "Stage.expected_arrivals"], ""),
        ("A count over time, with the window's start and 'ongoing' or its end",
         ["MeasureObservation.window_start", "MeasureObservation.window_end", "ImpactStatement.window_start",
          "ImpactStatement.window_end"], ""),
        ("The case list: key, last state, waiting since, value, who, channel",
         ["Case.case_key", "Case.last_state", "Case.waiting_since", "Case.value", "Case.party_id", "Case.channel"], ""),
        ("Each case harmed or not, as of when", ["IncidentCase.harm", "IncidentCase.harm_as_of"], ""),
        ("How each case was found", ["IncidentCaseFinding.found_how"], ""),
        ("Slices affected and not affected", ["ImpactStatement.not_affected", "Case.channel"], ""),
        ("For each move, what happens if it fails: retried, moves on, stranded", ["Move.if_not", "Move.recovery"], ""),
        ("The sizing figures, each with its basis, affected kept apart from impacted",
         ["ImpactStatement.affected", "ImpactStatement.impacted", "ImpactStatement.figure_basis",
          "ImpactStatement.missing_volume"], ""),
        ("For a business check: expected against actual, per case line",
         ["OutcomeComparison.expected", "OutcomeComparison.actual", "CaseLine.units"], ""),
        ("For a notice: each subscription post's outcome", ["SubscriptionPost.outcome", "SubscriptionPost.answered_at"], ""),
    ],
    "V4": [
        ("The changes around the start time on the placed part and the parts it calls",
         ["Change.time", "Change.kind", "Change.component_id", "ComponentCall.callee_id"], ""),
        ("The changes suspected in this incident, each suspected, ruled in or ruled out",
         ["IncidentChange.change_id", "IncidentChange.status"], ""),
        ("The release running when the signal began", ["Component.version"], ""),
        ("Traffic: arrivals into the placed stage against normal, and how normal is set",
         ["MeasureObservation.value", "Stage.expected_arrivals", "Baseline.method"], ""),
        ("Known errors on those parts", ["KnownError.component_id", "KnownError.diagnosis"], ""),
        ("The stated objective, if any, for 'degraded within the objective'", ["Expectation.objective"], ""),
        ("An outage the sender announced, and from when", ["DependencyNotice.words", "DependencyNotice.says_from"], ""),
        ("Open incidents on those parts", [],
         "model gap: no link from an incident to the parts it is on before Location is stated at 2.6"),
        ("Planned events", [], "model gap: no entity holds a planned event"),
        ("Each item marked tested or not yet, and the records searched", [],
         "kept as steps 2 and 2.1's entries in the running record (V0), not on this view"),
    ],
    "V5": [
        ("The failure modes that apply to the implicated moves and hops",
         ["FailureMode.id", "FailureMode.hop", "Hop.target"], ""),
        ("Each one's test, what it shows when it is not the cause, and when it is",
         ["FailureMode.test", "FailureMode.expected", "FailureMode.seen"], ""),
        ("The result: ruled in, ruled out or open", ["Incident.notes"], ""),
        ("The cases each explains, and those still unexplained", ["IncidentCase.failure_mode_id", "IncidentCase.case_key"], ""),
        ("The location once stated: part, operation, code",
         ["Location.component_id", "Location.operation_name", "Location.code_ref", "Operation.operation_name"], ""),
        ("Where it sits and who runs it", ["ImpactStatement.fault_locus"], ""),
        ("The mitigation it points to, and its kind", ["Location.remedy_id", "Location.mitigation_kind"], ""),
        ("How sure the location is", [], "model gap: Location has no attribute for how sure"),
        ("The remedies it points to, and whether each needs approval",
         ["FailureMode.remedy_id", "Remedy.action", "Remedy.kind", "Remedy.needs_approval"], ""),
        ("The problem request, with the configuration item it is raised against",
         ["Problem.id", "Problem.ci_id", "IncidentProblem.problem_id"], ""),
    ],
    "V6": [
        ("The priority and the scheme it is set under", ["Priority.value", "Priority.scheme_id", "SeverityScheme.id"], ""),
        ("The impact level that feeds it", ["ImpactStatement.level"], ""),
        ("The major-incident threshold", ["SeverityScheme.major_threshold"], ""),
        ("Whether customers can see the failure", ["State.visible_to_customer", "FailureMode.customer_told"], ""),
        ("The roles filled and by whom", ["IncidentRole.role", "IncidentRole.party_id", "Party.name", "Role.duty"], ""),
        ("For the implicated parts: owner, on-call, criticality, and whether a third party runs them",
         ["Component.owner_party_id", "Component.on_call_party_id", "Component.criticality", "Component.is_third_party",
          "Subscription.is_third_party", "Subscription.party_id"], ""),
        ("For a part made of people, the parties who perform it", ["Component.kind", "ComponentParty.party_id"], ""),
        ("For parties, how to reach them", ["Party.contact_ref", "Party.maintained_where"], ""),
    ],
    "V7": [
        ("The statement: what customers cannot do, how many, since when, where the problem sits",
         ["ImpactStatement.impacted", "ImpactStatement.window_start", "ImpactStatement.fault_locus"], ""),
        ("What is not affected, how each figure is known, and the next update", [],
         "model gap: not_affected and figure_basis are marked used at step 5 only, and no attribute holds the next update"),
        ("Who has been sent it, and when",
         ["Communication.audience", "Communication.sent_at", "Communication.statement_id"], ""),
        ("The answer owed to whoever came in: the reporter about their case, the asker about the flow, the sender",
         ["Report.answer", "Report.answered_at", "HealthQuestion.answer", "HealthQuestion.reason",
          "DependencyNotice.sender_reference", "Case.last_state", "Case.waiting_since"], ""),
        ("How to reach them", ["Party.contact_ref"], ""),
        ("Who owns the part located, to name in the statement and to escalate to", ["Component.owner_party_id", "Party.name"], ""),
    ],
}

EXTRA_NOTE = {"V1": "CheckFinding's keys, which no step names, so a check's findings can be listed",
              "V4": "MeasureObservation.value, Stage.expected_arrivals and Baseline.method, so step 2.1 can rule traffic "
                    "in or out without opening the case view",
              "V6": "Role.name and Role.duty, marked every step, so the roles can be named where they are filled"}

# the header and timeline: on V0's face at every step
V0_FACE = ["Incident.status", "Incident.way_in", "Priority.value", "IncidentRole.role", "IncidentRole.party_id",
           "Arrival.kind", "Arrival.arrived_at", "Party.name", "Communication.audience", "Communication.sent_at",
           "IncidentEntry.method_step", "IncidentEntry.kind", "IncidentEntry.says", "IncidentEntry.status_after",
           "IncidentEntry.at", "IncidentEntry.by"]

# the statement itself: on V7's face at step 8 for every way in, whichever walk named which of its fields
V7_FACE = ["ImpactStatement.impacted", "ImpactStatement.window_start", "ImpactStatement.fault_locus",
           "Communication.statement_id"]
# the owner of the part located, on V7's face at step 8 for every way in (tabletop 01, finding 16)
V7_OWNER = ["Component.owner_party_id"]
# fields a way in names that no walk listed: a relayed report says whom it speaks for (tabletop 01, finding 4)
WAY_NEEDS = {("walk 03", "0"): ["Report.on_behalf_of"],
             # a notice from a supplier is matched to the subscriptions its sender holds (conceptual model change 4)
             ("walk 05", "0"): ["Subscription.party_id"]}

ENTRY = ["IncidentEntry.method_step", "IncidentEntry.kind", "IncidentEntry.says", "IncidentEntry.at", "IncidentEntry.by"]
STATUS = ["Incident.status", "IncidentEntry.status_after"]
# what each step records, beyond its entry in the running record
STEP_NEEDS = {"3": ["Expectation.satisfied_when", "Expectation.objective"],
              # step 2.1 asks what changed in "the part, its dependencies or its traffic"
              "2.1": ["MeasureObservation.value", "Stage.expected_arrivals", "Baseline.method"],
              # step 2.2 asks who runs the part, and 2.S pulls in "the owner, on-call or third party the search points
              # to": what the part is, the parties who perform a part made of people, and the subscriber who runs an
              # endpoint (conceptual model changes 1, 2 and 4); 2.A engages the performer to apply a remedy
              "2.2": ["Component.kind", "Subscription.party_id"],
              "2.S": ["Component.kind", "ComponentParty.party_id", "Subscription.party_id"],
              "2.A": ["ComponentParty.party_id"]}

WRITES = {
    "0": ["Arrival.incident_id", "Incident.opened_by"] + STATUS,
    "2": STATUS,
    "3": ["IncidentCase.harm", "IncidentCase.harm_as_of"],
    "4": ["ImpactStatement.window_start", "ImpactStatement.window_end"],
    "5": ["ImpactStatement.impacted", "ImpactStatement.affected", "ImpactStatement.figure_basis",
          "ImpactStatement.not_affected", "IncidentCaseFinding.found_how"],
    "7": ["Priority.value", "Priority.scheme_id"],
    "8": ["Communication.audience", "Communication.sent_at", "Communication.statement_id", "Report.answer",
          "Report.answered_at", "HealthQuestion.answer", "HealthQuestion.reason"],
    "S": ["IncidentRole.role", "IncidentRole.party_id"],
    "2.5": ["Incident.notes", "IncidentCase.failure_mode_id"],
    "2.1": ["IncidentChange.change_id", "IncidentChange.status"],
    "2.6": ["Location.component_id", "Location.operation_name", "Location.code_ref", "Location.mitigation_kind",
            "Location.remedy_id"],
    "2.7": ["Problem.id", "Problem.ci_id", "IncidentProblem.problem_id"],
    "2.A": STATUS,
    "2.S": ["IncidentRole.role", "IncidentRole.party_id"],
}

# every way in in ways_in.csv: the walk that tested it, what holds its arrival, the view it opens on, the views it
# moves to at step 0, and how
WAYS = [
    ("A monitor reports it", "walk 01", "Alert", "V1", "V2a", "every step the alert's part serves (up from the part)"),
    ("An affected party reports it", "walk 03", "Report", "V1", "V3; V2a",
     "V3 places the case named (its state and stage), then out to the others in its state; V2a marks its step"),
    ("Technical staff notice", "", "Arrival only: no subtype holds what they looked at", "V1", "V2a",
     "from what they looked at, up to the step"),
    ("A supplier, partner or dependency gives notice", "walk 05", "DependencyNotice", "V1", "V2a",
     "at the part it is matched to, and every step that part serves (out from the dependency)"),
    ("A change is suspected", "", "Arrival only: no subtype holds the change named", "V1", "V3; V2a",
     "the symptom first: V3 places the cases the arrival describes (their state and stage), V2a marks their steps; "
     "the change named is one hypothesis for 2.1 (V4), not the placement"),
    ("A business check finds mismatches after the fact", "walk 04", "BusinessCheck", "V1", "V3; V2a",
     "V3 on the items and cases the findings name; V2a marks their steps"),
    ("Someone asks for the health of a flow", "walk 02", "HealthQuestion", "V1", "V2a",
     "on the flow named (down from the flow); its stages' health is read on V2b, from step 2.4"),
]

NEXT = {
    "0": "Log the arrival (V1), place it on the view your way in opens, and record the placement in the running record",
    "1": "Read the chosen stage's expectation; where its bound says 'not stated', record that and go on",
    "2": "Rule out each explanation on V4; for 'recovered by itself', read the cases on V3; close as an event or go on",
    "3": "Compare the cases against normal and mark harm confirmed, none or undetermined, as of now",
    "4": "Read the window's start from the count over time and take a fresh count to say 'ongoing' or stopped",
    "5": "Record the sizing figures, each with its basis, and keep affected apart from impacted",
    "6": "Read each failed move's recovery and the bound; record whether it must be handled now",
    "7": "Set the priority under the scheme, or use the fallback shown",
    "8": "Send the statement to each audience and answer whoever came in",
    "S": "Check the threshold and the triggers; escalate or declare, to the people listed",
    "2.0": "Record expected against actual, where the cases stop, the shape and the slices, from the case view",
    "2.1": "Take each change that lines up with the start, on the part or the parts its move uses, as a hypothesis to "
           "test on V5; read arrivals against normal to rule traffic in or out",
    "2.2": "Record where the part sits against the flow's span and who runs it, or 'not yet known'",
    "2.3": "Run each applicable failure mode's test and record which cases it explains",
    "2.4": "Go down the flow level by level from the unhealthy stage, recording each level, until the part is found or "
           "the search stops",
    "2.5": "Record each hypothesis as ruled in, out or open, with its test, result and the cases it explains",
    "2.6": "Record the location and the kind of mitigation, and hand it to the impact statement",
    "2.7": "Raise the problem request against the configuration item, with the notes",
    "2.A": "If a remedy stops the harm, hand it to part 3 now, with approval where it needs it, and mark the incident "
           "mitigated",
    "2.S": "Pull in the owner, on-call or third party the search points to, and record the role filled",
}


def read(name):
    with open(HERE / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def split(cell):
    return [x.strip() for x in cell.split(";") if x.strip()]


def is_link(row):
    keys = row["key"]
    name = row["attribute"]
    return "FK" in keys or (("PK" in keys or "AK" in keys) and (name == "id" or name.endswith(("_id", "_key"))))


def related_ids(a, b, model, rels):
    """The attribute that says which B an entry A>B names: A's own column that points at B, or the column of the
    association between them that does, or else B's own single-attribute key. None when B is known only by a
    composite key (a child row)."""
    names = {f"{m['entity']}.{m['attribute']}": m for m in model}
    for r in rels:
        if r["from_entity"] == a and r["to_entity"] == b:
            through = r["through"].split(" (")[0].split(";")[0].strip()
            if through.startswith(a + ".") and through in names:
                return through
            hit = [f"{m['entity']}.{m['attribute']}" for m in model
                   if m["entity"] == through and f"FK -> {b}." in m["key"] and m["entity"] not in (a, b)]
            if hit:
                return hit[0]
    pk = [m["attribute"] for m in model if m["entity"] == b and "PK" in m["key"]]
    return f"{b}.{pk[0]}" if len(pk) == 1 else None


def walk_needs():
    """{(walk, step): set of plain attributes the walk row names in data_needed}, superseded names mapped to new.
    A relationship entry A>B contributes the attribute that says which B (related_ids), so a thing a walk names only
    through a relationship (a step's stage, the parts a move uses) reaches the face."""
    superseded = {r["old"]: r["new"] for r in read("triage-superseded.csv")}
    model = read("triage-data-model.csv")
    rels = read("triage-relationships.csv")
    need = defaultdict(set)
    for w, (f, _) in WALKS.items():
        for r in read(f):
            if r["data_needed"] == "-":
                continue
            for d in r["data_needed"].split("; "):
                d = superseded.get(d.strip(), d.strip())
                if ">" not in d:
                    need[(w, r["step"])].add(d)
                else:
                    ident = related_ids(*d.split(">"), model, rels)
                    if ident:
                        need[(w, r["step"])].add(ident)
    return need


def gap_kinds(attr, maps):
    rows = [r for r in maps.get(attr, []) if r["scenario"].startswith("walk")]
    note = ""
    if not rows:
        rows, note = maps.get(attr, []), " (no walk)"
    out = {}
    for kind, prefixes in GAP_KINDS.items():
        hit = [r for r in rows if r["status"].startswith(prefixes)]
        if hit:
            out[kind] = attr + (" (some walks)" if len(hit) < len(rows) else "") + note
    return out


def build():
    """Return {file name: (header, rows)} for the five view files."""
    model = read("triage-data-model.csv")
    by_name = {f"{r['entity']}.{r['attribute']}": r for r in model}
    maps = defaultdict(list)
    for r in read("triage-data-model-eshop.csv"):
        maps[r["entity_attribute"]].append(r)
    steps = [(r["step"], r["question"]) for r in read("parts.csv") + read("draft-part2.csv")]
    need = walk_needs()
    # needs the method's own text states, which no walk listed: step 3 judges cases "not meeting the expectation";
# step 2.1 asks about traffic
    for s, attrs in STEP_NEEDS.items():
        for w in WALKS:
            need[(w, s)] = set(need[(w, s)]) | set(attrs)
    for (w, s), attrs in WAY_NEEDS.items():
        need[(w, s)] = set(need[(w, s)]) | set(attrs)
    writes = {s: ENTRY + WRITES.get(s, []) for s, _ in steps}

    def every(a):
        return by_name[a]["used_by_steps"].startswith(EVERY)

    def used_at(a, s):
        """The step uses, names or records the attribute."""
        return (s in split(by_name[a]["used_by_steps"]) or every(a)
                or any(a in need[(w, s)] for w in WALKS) or a in writes[s])

    fed = {}
    for vid, _, _, served, ents, extra, _, _ in VIEWS:
        f = [a for a, r in by_name.items() if r["entity"] in ents
             and (vid == "V0" if every(a) else any(used_at(a, s) for s in served))]
        fed[vid] = f + [a for a in extra if a not in f]
    views_of = {s: [v[0] for v in VIEWS if s in v[3]] for s, _ in steps}
    # at step 0 a way in uses only the views it opens on and moves to; the others are not opened for it
    step0 = {walk: ["V0"] + split(opens) + split(moves) for _, walk, _, opens, moves, _ in WAYS if walk}

    def first_holder(a, s):
        return next((v for v in views_of[s] if v != "V0" and a in fed[v]), "V0")

    fields = []
    for vid, _, _, served, *_ in VIEWS:
        for s in served:
            others = [v for v in views_of[s] if v != "V0"]
            for a in fed[vid]:
                if not (used_at(a, s) or (vid == "V0" and a in V0_FACE)):
                    continue
                named = [w for w in WALKS if a in need[(w, s)] and (s != "0" or vid in step0[w])]
                recorded = a in writes[s] and (vid == "V0" and not others or vid == first_holder(a, s))
                if vid == "V0":
                    elsewhere = any(a in fed[v] for v in others)
                    face = a in V0_FACE or ((named or recorded) and not elsewhere)
                else:
                    fixed = vid == "V7" and s == "8" and a in V7_FACE + V7_OWNER
                    face = bool(named or recorded or fixed)
                if face:
                    tier = "face"
                    if a in V0_FACE and vid == "V0":
                        ways = "every way in (header and timeline)"
                    elif vid == "V7" and s == "8" and a in V7_FACE:
                        ways = "every way in (the statement)"
                    elif vid == "V7" and s == "8" and a in V7_OWNER:
                        ways = "every way in (owner of the part located)"
                    elif recorded and not named:
                        ways = "every way in (recorded here)"
                    else:
                        ways = "all five walks" if len(named) == len(WALKS) else "; ".join(named)
                else:
                    tier, ways = ("link" if is_link(by_name[a]) else "one click"), ""
                fields.append({"view_id": vid, "step_id": s, "attribute": a, "tier": tier, "ways_in": ways,
                               "recorded_here": "yes" if recorded and face else "",
                               "gap_kind": "; ".join(k + (" (some walks)" if "(some walks)" in v else "")
                                                     for k, v in gap_kinds(a, maps).items())})
    order = {"face": 0, "link": 2, "one click": 1}
    fields.sort(key=lambda r: ([v[0] for v in VIEWS].index(r["view_id"]),
                               [s for s, _ in steps].index(r["step_id"]), order[r["tier"]]))

    views = []
    for vid, name, task, served, ents, extra, reuses, prior in VIEWS:
        gaps = defaultdict(list)
        for a in fed[vid]:
            for kind, txt in gap_kinds(a, maps).items():
                gaps[kind].append(txt)
        face = list(dict.fromkeys(r["attribute"] for r in fields if r["view_id"] == vid and r["tier"] == "face"))
        groups = defaultdict(list)
        for s in served:
            rec = tuple(r["attribute"] for r in fields if r["view_id"] == vid and r["step_id"] == s and r["recorded_here"])
            if rec:
                groups[rec].append(s)
        records = "; ".join(f"{', '.join(ss) if len(ss) < len(ALL_STEPS) else 'every step'}: {', '.join(rec)}"
                            for rec, ss in groups.items())
        shows = SHOWS[vid]
        views.append({"view_id": vid, "name": name, "task": task, "steps_served": "; ".join(served),
                      "shows": "; ".join(p for p, _, _ in shows),
                      "shows_unfed": "; ".join(p for p, a, _ in shows if not a),
                      "records": records, "face": "; ".join(face), "fed_by": "; ".join(fed[vid]),
                      "extra": EXTRA_NOTE.get(vid, ""),
                      "gaps_no_store": "; ".join(gaps["no store"]), "gaps_not_stated": "; ".join(gaps["not stated"]),
                      "gaps_proposed": "; ".join(gaps["proposed only"]), "reuses": reuses, "prior_art": prior})

    vsteps = [{"step_id": s, "question": q, "view_ids": "; ".join(views_of[s]), "writes": "; ".join(writes[s]),
               "responder_does_next": NEXT[s]} for s, q in steps]
    shows = [{"view_id": vid, "phrase": p, "fed_by": "; ".join(a), "unfed_reason": why}
             for vid, *_ in VIEWS for p, a, why in SHOWS[vid]]
    ways = [{"way_in": w, "walk": walk or "none (untested)", "arrival_held_as": held, "opens_on": opens,
             "moves_to": moves, "how": how, "beside_every_step": "V0"} for w, walk, held, opens, moves, how in WAYS]
    out = {}
    for name, rows in (("views.csv", views), ("view-steps.csv", vsteps), ("view-fields.csv", fields),
                       ("view-shows.csv", shows), ("view-ways-in.csv", ways)):
        out[name] = (list(rows[0]), rows)
    return out


def render(header, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=header, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def main():
    for name, (header, rows) in build().items():
        with open(HERE / name, "w", newline="", encoding="utf-8") as f:
            f.write(render(header, rows))


if __name__ == "__main__":
    main()
