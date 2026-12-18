# First session, and how the method changes from here

The sequence verifies before it builds. The person directing the work supplies judgment and pointers, never content.

## Where the work stands

1. **Built:** the method, its model and views; tested only on a sample application with invented incidents.
2. **Next:** replay closed, low-severity incidents with the evidence of the time, and compare (SETUP.md, Measures). The steps below are that work.
3. **Ahead:** mitigation, and live incidents.

## Step 1. Read

SETUP.md, THINKING.md, INQUIRY.md, this file. Then the files they point to, in this order: `model/parts.csv`, `model/draft-part2.csv`, `model/ways_in.csv`, `guide/IMPACT-STATEMENT-FORM.md`, `model/SUPPLY-MAP-README.md`, `model/VIEWS-README.md`, `tabletop/01-change-suspected/DEBRIEF.md` and `FINDINGS.md`. Open `views-page.html` in a browser. Run the four checkers (SETUP.md). Then send the person directing the work the say-back (SETUP.md, "How to work with the person directing the work", rule 1), drawing on the job ladder (THINKING.md section 1) and why this method against the alternatives (section 4).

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
- **Configuration-item criticality often reflects enterprise risk, not one line of business's importance.** Do not feed it to priority unchecked. Record what it measures and who sets it (INQUIRY.md T1.4). During the replay, proposing a priority is your call, not a question: triage step 7 (set priority) proposes it from the harm found, records the configuration rating as one input, and reports what the rating measures. The incident process decides priority and declaration; the replay compares the proposal with what it actually decided.
- **Flow maps with no failure modes recorded.** Triage step 2.3 (run the known tests) then answers "none known", which is a valid answer. Recording failure modes against a map is a later supply task, not a precondition.
- **No flow model for the incident's flow, or no business flow at all.** An incident on a flow with no flow model: work out the business context from the incident's evidence and the code, mark it as worked out, and keep it (THINKING.md, D21). An incident that touches no business flow: record "no flow" and work it through the field's general practice; there is nothing to build for it (D20).
- **No known-error records, or none linked to parts.** Triage step 2 (rule out no harm) asks first whether the problem is already known; it then answers "no record". That is a finding about supply, not a stop.

## Step 3. Choose one real past low-severity incident

Criteria `[judgment]`: closed; low severity; touched a business flow with identifiable cases (a flow with no flow model is a fair choice: its replay exercises working the business context out); its timeline and evidence still retrievable (INQUIRY.md T1.9); preferably not caught by the alert that should have caught it, or reported first by a person. Prefer a silent business failure or one with messy data over a loud, change-caused fault, since section 4 of THINKING.md expects the method to add least on the latter and tabletop 01 already covered that kind. Check the evidence exists, then propose one incident and two alternates, each with its reasons against these criteria. The person directing the work judges whether the choice is fair and representative; bring the proposal and carry on preparing the first-ranked incident meanwhile, without waiting. An incident that touches no business flow is not the replay this round: it is worked through the general practice and has no cases to count. Count it and record "no flow".

## Step 4. Map the supply map to the real systems, the chosen incident's fields first

Start with the fields the chosen incident's flow and way in need (the walk rows for that way in, `model/walk-0*.csv`, column `data_needed`, show which); map the rest of the supply map after the first replay. In a copy of `model/supply-map.csv` kept for your environment, fill per field: the real system of record, the key it is reached by, and whether it is held, held under a different key, or not held. Group by kind; reference and runtime fields come first, since they decide whether a replay can be run from records. Note where a field is held but not by a key a triage step could join on (the gap may be the link, not the data). Record the counts the way `SUPPLY-MAP-README.md` does.

## Step 5. Replay the method with only the evidence of the time

1. Fix the timeline from the incident record: first arrival, and when each later reading became available. Record the incident's moments: reported or detected, impact stated, fault located, harm stopped, and harm started where it can be dated.
2. Start at the first arrival. At each triage step (Part 1, then Part 2 where it applies), answer the step's question using only evidence that existed by then. At triage step 0, where the incident touches no business flow, record "no flow" and continue on the general practice; where the flow has no flow model, work out its business context from that evidence and the code and mark it as worked out ("Expected at the destination, not blockers" above). At triage steps 7 and S, the method proposes priority and declaration; set the proposal beside what the incident process decided. Record per step: the answer; the evidence it rests on; how sure; what is not known; any decision point. That is the running-record shape finding 20 asks for, so the replay also tests it.
3. Where a step cannot be answered, record why: data not held, held but not joinable, held but not available until later, or a gap in the method.
4. Write the impact statement the method would have produced at each update point, in the form `IMPACT-STATEMENT-FORM.md` gives, and compare it with what was actually said and when.
5. Afterwards, record hindsight separately: the true cause, the true harm, and at which step the method would have known each, against when the incident record shows it was known.
6. Note where the real responders did something the method has no step for.
7. Compare, moment by moment, the method's answers with how the incident was actually worked: when each moment was reached, and what was said (SETUP.md, Measures).

Running the same incident without the method (a capable agent with only the arrival and the evidence of the time) is the comparison THINKING.md section 4 describes; propose it with its cost (the time and runs it takes), and the person directing the work decides.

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

A short note, kept current: checked; corrected; still unknown; findings acted on; next. It is where the person directing the work reads where things stand.

## After the first replay

- Design the supervisor report on the replayed incident (THINKING.md section 14, finding 20; INQUIRY.md T2.3, T2.4), with the person directing the work judging fit.
- Replay further incidents, chosen to cover other ways in and other failure kinds, especially ones where data was messy or missing.
- Start the before measure (INQUIRY.md T3.5) from records, which needs nothing built.
- Part 3 (stop the harm) is designed when replays show what the responders did to restore and what the method should have prompted.
- Business context worked out during a replay (THINKING.md, D21) is kept toward the flow's model.
