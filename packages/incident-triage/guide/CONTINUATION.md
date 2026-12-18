# First session, and how the method changes from here

The sequence verifies before it builds. The person directing the work supplies judgment and pointers, never content.

## Where the work stands

The method is still being built, in stages (THINKING.md section 1, "The effort's stages"); using it at work is one of the ways it is built.

1. **Drafted and walked on invented cases:** the method (Parts 1 and 2), its model and views, the supply map; one tabletop round. Tested only on a sample application.
2. **Open now, the build's next rounds:** stage 4, the first walk on a real instance, which only the environment you work in can supply; stage 6, further rounds of cases after it; and the two ways in not yet walked (D6), walked when a real incident arrives that way. The first round at work is a walk of the method on one real past incident with the evidence of the time. The steps below are that round, and the same steps run each later round.
3. **Ahead:** Part 3 (stop the harm) and mitigation; stage 7, the measure (timing incidents before and after), once rounds on real cases have run.

## Step 1. Read

SETUP.md, THINKING.md, INQUIRY.md, this file. Then the files they point to, in this order: `model/parts.csv`, `model/draft-part2.csv`, `model/ways_in.csv`, `guide/IMPACT-STATEMENT-FORM.md`, `model/SUPPLY-MAP-README.md`, `model/VIEWS-README.md`, `tabletop/01-change-suspected/DEBRIEF.md` and `FINDINGS.md`. Open `views-page.html` in a browser. Run the four checkers (SETUP.md). Then send the person directing the work the say-back (SETUP.md, "How to work with the person directing the work", rule 1), drawing on the job ladder and the stages (THINKING.md section 1) and what the method adds (section 4).

## Step 2. Verify, and keep a delta report

Go through THINKING.md and INQUIRY.md. For every claim tagged `[assumption]` or `[recalled — verify]`, and every T1 question:

- read the source where you work, or the published source;
- write one row: *the package believed X; the source shows Y; this changes Z*; with the source named;
- mark each claim confirmed, corrected or still unchecked (with what would check it).

**The delta report is yours.** It is the first record written and comes before any change to the method or model. It is not handed to the person directing the work. What reaches them is a short summary, a few findings at most, each in one shape: what was found; what it means for the method, in plain terms; whether it blocks the next step; what you will do about it. Most findings will block nothing.

**T1 questions are answered by reading.** Where an answer needs a pointer only a person has (which system, which space, which record), ask for that pointer only when the very next step needs it, one at a time, and then read. Do not ask anyone to state an answer from memory. A T1 question that cannot be answered yet is marked with the pointer still needed and does not hold up the work.

**Nothing waits for all of T1.** Step 3 starts once the few T1 questions INQUIRY.md marks as blocking it are answered; the rest are answered as the later steps reach them.

### Expected at the destination, not blockers

These differences from the package are expected. Record each in the delta report and carry on.

- **An identifier that joins records to an application is not the case key.** Configuration, change and incident records are usually joined by an application or configuration-item identifier. Harm is judged on cases (an order, an application, a payment), so the case key is a separate question (INQUIRY.md T1.2). Record both; neither stops the replay.
- **Configuration-item criticality often reflects enterprise risk, not one line of business's importance.** Do not feed it to priority unchecked. Record what it measures and who sets it (INQUIRY.md T1.4). During the replay, proposing a priority is the method's output, not a question: triage step 7 (set priority) proposes it from the harm found, against the organisation's levels as you read them for this incident, your reading checked with the person directing the work and marked unconfirmed until they answer (SETUP.md, rule 12), records the configuration rating as one input, and reports what the rating measures. The incident process decides priority and declaration; the replay compares the proposal with what it actually decided.
- **Flow maps with no failure modes recorded.** Triage step 2.3 (run the known tests) then answers "none known", which is a valid answer. Recording failure modes against a map is a later supply task, not a precondition.
- **No flow model for the incident's flow, or no business flow at all.** An incident on a flow with no flow model: work out the business context from the incident's evidence and the code, mark it as worked out, and keep it (THINKING.md, D21). An incident that touches no business flow: record "no flow" and work it through the field's general practice; there is nothing to build for it (D20).
- **No known-error records, or none linked to parts.** Triage step 2 (rule out no harm) asks first whether the problem is already known; it then answers "no record". That is a finding about supply, not a stop.

## Step 3. Propose the round: one real past low-severity incident

First read the organisation's severity levels and state your reading of which count as low severity for choosing this round's case, for the person directing the work to confirm or correct (SETUP.md, rule 12; INQUIRY.md T1.3). The answer holds for this choice; a later round or another situation is read again. Criteria `[judgment]`: closed; low severity as the organisation defines it; touched a business flow with identifiable cases (a flow with no flow model is a fair choice: its replay exercises working the business context out); its timeline and evidence still retrievable (INQUIRY.md T1.9); preferably not caught by the alert that should have caught it, or reported first by a person. Prefer a silent business failure or one with messy data over a loud, change-caused fault, since section 4 of THINKING.md expects the method to add least on the latter and tabletop 01 already covered that kind. Why a real incident first, not a cheaper test (THINKING.md A5): the cheaper rungs already ran on the sample application (posed cases as the five walks, one tabletop), and what stage 4 tests is the model on real data, which only a real case supplies. Check the evidence exists, then propose one incident and two alternates, each with its reasons against these criteria and the open stage it serves. Which incident is a fit call: it is chosen with the person directing the work. With the proposal, state the line at which this round is good enough; close the round against that line and list what goes to later. While they judge it, read what the candidates have in common (step 4's systems and keys); prepare one incident in depth once it is chosen. An incident that touches no business flow is not the replay this round: it is worked through the general practice and has no cases to count. Count it and record "no flow".

## Step 4. Map the supply map to the real systems, the chosen incident's fields first

Start with the fields the chosen incident's flow and way in need (the walk rows for that way in, `model/walk-0*.csv`, column `data_needed`, show which); map the rest of the supply map after the first replay. In a copy of `model/supply-map.csv` kept for your environment, fill per field: the real system of record, the key it is reached by, and whether it is held, held under a different key, or not held. Group by kind; reference and runtime fields come first, since they decide whether a replay can be run from records. Note where a field is held but not by a key a triage step could join on (the gap may be the link, not the data). Record the counts the way `SUPPLY-MAP-README.md` does.

## Step 5. Walk the method on the incident, with only the evidence of the time

This is a walk on a real instance (stage 4): its output is the method's answers and gaps at each step, and what they change in the method, not a report on the incident.

**How it runs: as tabletop 01 ran, on a real incident.** Read `tabletop/01-change-suspected/README.md`, `play-log-run1.csv` and `DEBRIEF.md` first; this is the same play with real records in place of invented ones.

- **Seats.** A fresh agent is the **responder**: it gets only the first arrival, the method and the views, never the rest of the incident record. A second fresh agent is the **controller**: it holds the incident record and hands over a reading only when the responder asks for it, and only as it existed at that moment, with its time; what the record does not hold, it says so and logs it. You relay between them and report to the person directing the work. You chose the incident and have read its record, so you neither respond nor control: whoever knows the record steers, even by the examples they give. Do not suggest what to challenge or hint at the record in how you frame a turn. When the person challenges an entry, the challenge goes to the responder as it stands; you do not answer for it.
- **One triage step per turn, logged.** Each turn's entry: the step; the responder's conclusion; the way in it chose and why (step 0); its evidence, each item with its source and time; how sure it is; what it does not know; the readings it asked for and what came back (or that the record does not hold them); any decision point (escalate, roll back, declare), with the responder's recommendation; and findings, each labelled by kind: model, view, method, supply, or test design. This is the running-record shape finding 20 asks for, so the walk also tests it. Check each entry's shape yourself before it goes anywhere.
- **Example, from tabletop 01, triage step 0 (invented case on the sample application):** conclusion: placed on the order flow, stage "Accept the order", flow step not yet placed; way in: "an affected party reports it", not "a change is suspected", because the arrival is a symptom customers saw and the suspected change is someone's guess, kept as a lead; how sure: medium on the stage, low on the step; not known: which step cancels the orders, whether all orders are affected, what the change altered; readings asked: the flow's steps, two affected orders with their status history, what the change altered and when; findings: a view fault (the flow view was empty before placement) and a model finding (an arrival can hold only one way in, and this one was both a report and a suspected change).
- **How the person takes part is their call, put once before the walk starts, with your recommendation.** Either they follow it as it runs, or they read it at a debrief. **Following does not stop the walk:** each entry goes to them as it is logged and the walk carries on; where the responder asks for a decision, its recommendation stands and is logged unless they override it; they step in when they choose. Put the option with its cost in their time, not only in turns. In tabletop 01 the per-step gates were dropped after three steps, because a supervisor's per-step judgment added little that the record and the debrief could not; what only the person could give was fit, judged on the whole run. Either way, a reading of the organisation's terms reaches them during the walk as it arises (SETUP.md, rule 12), and the walk carries on. Label anything asked of them as **in the walk** (as the incident's supervisor) or **about the method** (as the person directing the work); remarks about the method are logged separately and do not change the play.
- **The debrief,** in pieces: did the method get there (the responder's location and impact statement against what the record shows happened); then fit (where they would have stepped in, what they could not follow, what was missing); then the findings, triaged (step 6).

**What the walk records, and who does it.**

1. Before play, you fix the timeline from the incident record: first arrival, and when each later reading became available. Record the incident's moments: reported or detected, impact stated, fault located, harm stopped, and harm started where it can be dated.
2. The responder starts at the first arrival. At each triage step (Part 1, then Part 2 where it applies), answer the step's question using only evidence that existed by then. At triage step 0, where the incident touches no business flow, record "no flow" and continue on the general practice; where the flow has no flow model, work out its business context from that evidence and the code and mark it as worked out ("Expected at the destination, not blockers" above). At triage steps 7 and S, the method proposes priority and declaration; set the proposal beside what the incident process decided. Record per step: the answer; the evidence it rests on; how sure; what is not known; any decision point.
3. Where a step cannot be answered, record why: data not held, held but not joinable, held but not available until later, or a gap in the method.
4. The responder writes the impact statement the method would have produced at each update point, in the form `IMPACT-STATEMENT-FORM.md` gives, and compare it with what was actually said and when.
5. After play, you record hindsight separately: the true cause, the true harm, and at which step the method would have known each, against when the incident record shows it was known.
6. Note where the real responders did something the method has no step for.
7. Compare, moment by moment, the method's answers with how the incident was actually worked: when each moment was reached, and what was said (SETUP.md, Measures).

Running the same incident without the method (a capable agent with only the arrival and the evidence of the time) shows what the method adds on that case (THINKING.md section 4, "What the method adds on a round"). If it needs nothing from the person directing the work and touches nothing they control, it is yours to run; otherwise propose it with its cost. Run extra or parallel runs only when each answers a question you can name.

## Step 6. Record findings, and the discipline for changing the method

Keep three records, separate from each other:

- **Findings log.** One row per finding: number, the incident or run, the triage step, kind (model, view, method, supply, test design), what was seen, evidence. Seed it with tabletop 01's deferred findings 2, 5, 8 and 17 and finding 20 (`tabletop/01-change-suspected/FINDINGS.md`), each marked as from an invented scenario on eShop.
- **Triage of findings.** Apply the relevance test (THINKING.md section 12) to each: act, defer (with what would bring it back), or drop (with why). A finding true but not decision-changing is deferred, not modelled.
- **Decisions log.** Settled decisions, working assumptions and open questions, kept apart: the decision or assumption, its reason, what it settles, and for an assumption what would confirm it. **Seed it with THINKING.md section 3.** A settled decision is not reopened by a later finding without bringing it back to whoever directs the work; an assumption is confirmed or dropped by them, never promoted to a decision by a session.

A change to the method, model or views is made only when:

1. a finding triaged **act** calls for it;
2. it is the smallest change that closes the finding;
3. it is shown on a **walked case** (a replayed incident, or one of the eShop walks for a change that touches them) answering the step's question it could not answer before;
4. the checkers pass, extended where the change adds a rule;
5. the readiness of each level it touches is restated (drafted, reviewed, walked), with real-incident evidence counted apart from eShop evidence.

An independent review by a session that did not make the change comes before calling a change reviewed. A green check is verification, not validation; only a walked case validates.

## Step 7. Keep a standing note

A short note, kept current: where the build stands, stage by stage; checked; corrected; still unknown; findings acted on; next. It is where the person directing the work reads where things stand.

**Coming back to the work.** The person directing the work returns on any day, in any session, with no history, and must not have to remember paths or wording. Keep every record of this work (standing note, findings log, decisions log, walk records) in one folder that the environment's rules allow you to write in, beside this package where they do, and keep its location the same. Then make the work findable from the instructions every session in their environment already reads (the project's CLAUDE.md or its memory): propose to them one short entry naming this work in plain words, the package's location and the records folder, with the instruction to read the guide and the standing note first and open with where the build stands. Show them the entry's exact text and the file it goes in; add it once they say yes. After that, any plain mention of the work ("let's pick up the incident response work") is enough.

## After the first round

Each round ends with where the build stands, by stage, in the standing note, and a proposal for the next round. Later rounds choose their cases from the test options in THINKING.md section 3 (A5): further real past incidents, published postmortems, or a case on a real flow, chosen to cover other ways in and other failure kinds; propose each with its reasons and choose it with the person directing the work. Also after the first round:

- Design the supervisor report on the replayed incident (THINKING.md section 14, finding 20; INQUIRY.md T2.3, T2.4), with the person directing the work judging fit.
- Start the before measure (INQUIRY.md T3.5) from records, which needs nothing built.
- Part 3 (stop the harm) is designed when replays show what the responders did to restore and what the method should have prompted.
- Business context worked out during a replay (THINKING.md, D21) is kept toward the flow's model.
