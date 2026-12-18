# What is known, and how the work is held

Every claim is tagged with the key in SETUP.md. Where a file in the package holds the detail, this file points to it rather than repeating it.

**How to read this file.** You know the domain already; what this file adds is the frame the work is held in. Sections 1 to 5 give that frame: the job each piece serves, the concerns kept apart, the settled decisions and working assumptions with their reasons, why this method rather than another, and the references the reasoning stands on. Sections 6 to 15 are the tagged knowledge underneath. Hold the work as its owner, not as a contractor handed a package: push back on anything here that the evidence does not support.

## 1. The job ladder

### The purpose, at the top

- **Two levels up:** reduce the business impact of incidents: **notice them sooner, state their impact sooner and correctly, stop the harm sooner.**
- **One level up:** work incidents from the business down.
- **This work:** answer an incident's questions (how bad, how far, where, what changed, what to do) by reasoning over an explicit model of the business process, its parts and how each can fail.
- The full commander's intent (purpose and end state), with its constraints and measures beside it, is in SETUP.md. **Accepted as a working draft by the person directing the work; to be confirmed in use.** What each of the three outcomes means operationally is still open (section 3, open questions).
- **Incident-first, with the business flow as a layer on top** (D18). Every incident is worked through the field's general practice; business-flow knowledge is added where an incident touches a flow. An incident that touches no business flow gets the general practice and a recorded "no flow", not a dead end (D20). A flow with no flow model gets its business context worked out from the incident's evidence and the code, marked as worked out, and kept, so flow models grow from the incidents that need them (D21).
- The field's names for the two lower rungs: working an incident from the business down rather than from the infrastructure up is **service impact analysis**; answering its questions by reasoning over a model of the business flow, its parts and how each can fail is **model-based diagnosis**. The method is held to the general form of these two (section 3, decision D2, settled by the person directing the work).
- What "working" would look like: every incident worked through the general practice, with an alert that harms no one closed as an event; and during an incident on a mapped flow, each question (how bad, how far, where, what changed, what to do) gets an answer that names the place in the business flow (flow, stage, step, part), how that part is failing, and what the answer came from; where the model cannot answer, it names the gap rather than guessing; and a fault the model does not know is reported as unknown to it while still narrowing where it is. `[judgment]`
- The measure of the purpose: record each real incident's moments, and compare the method's answers, given only the evidence that existed at each moment, with how the same incident was actually worked; then time incidents worked this way, per incident. Not started. `[judgment]`

### The effort's stages, and where each stands

| # | Stage | Status | What it produced |
|---|---|---|---|
| 1 | Frame: the purpose and its terms | done: the purpose accepted as a working draft by the person directing the work, to be confirmed in use; its outcomes' operational meanings still open | The purpose above; `GLOSSARY.md` |
| 2 | Review the models the triage steps trace to (flow model, case, impact model, links to service records and telemetry) | done | Readiness per model and level (section 7); gaps recorded as open model gaps |
| 3 | Walk: one scenario per way in, deriving the data model | done: five walks; two ways in not walked (D6), walked when a real incident arrives that way | The data model; `model/WALK-0*-README.md` |
| 4 | Test on a real instance: the first walk of the method on a real case with the evidence of the time | **open, due now.** The rerun on the sample application was skipped; the walk on real data was deferred until real systems could be reached, which is where you work. The first replay of a real past incident is this stage | none |
| 5 | Design the external views | done, good enough for a facilitated tabletop only | Nine views; `views-page.html` |
| 5a | Supply map | done | `model/supply-map.csv` |
| 6 | Tabletop and further rounds of cases | **open:** one round and one paired run done on the sample application; further rounds after stage 4, on real past incidents, published postmortems or a case posed on a real flow (no more invented ones on the sample application, D13) | `tabletop/01-change-suspected/` |
| 7 | Show the difference in production: time real incidents before and after, per incident (SETUP.md, Measures) | not started; it follows rounds on real cases in stages 4 and 6 | none |

The build is not finished: stages 4 and 6 have open work, and two ways in are not yet walked (D6). Replaying a real past incident with the evidence of the time is stage 4, the first walk of the method on a real instance; while stages 4 and 6 are open, using the method at work and building it are the same rounds (SETUP.md, "Your role"). The steps are CONTINUATION.md, steps 3 to 6.

### Each piece, and the job it serves one and two levels up

| Piece | One level up: the job it does | Two levels up: what that serves |
|---|---|---|
| **Triage method** (Part 1 is anyone harmed, Part 2 where is the fault; built for incidents on a flow with a flow model, with the business context worked out where no flow model exists; Part 3 stop the harm not yet built) | Answers an incident's questions in order, from evidence, naming gaps | State impact sooner; locate, and so restore, sooner |
| **Data model** (conceptual and logical; eShop mapping) | Lets each triage step's question be answered from held facts joined by keys, and says which facts are missing | The method run from records, not by hand, so it is fast enough to matter |
| **Supply map** | Says how each field the model needs comes to exist: kind, system of record, method, key | The model filled at incident time on real systems, so the method can run on real incidents |
| **Views** (nine) and the **supervisor's report** (first version only) | Show a person what each step concluded and on what evidence, so they can continue, question, redirect or stop | Safe supervision of the responder, which lets the method be trusted in use |
| **Impact statement form** (`IMPACT-STATEMENT-FORM.md`) | What step 8 says, with every figure's basis and harm kept apart from missing volume | State impact sooner, and correctly |
| **Tabletop 01 and the paired run** | Showed what the method adds beyond a capable agent (the statement's form and discipline, not detection) | Set what the method can claim on an invented case; further rounds use real cases |
| **This package** | Lets the build continue where real systems can be reached, and the method be used there, with its own records | Stages 4 and 6 run on real cases, then stage 7's measure |

Check at fixed moments, not only when you notice: before you build, launch a worker or report "nothing needs you", name the job one level up and check the step still serves it.

## 2. The concerns, kept apart

The work runs several concerns at different heights. Keep them separate; a finding in one is not a change to another until it passes the relevance test (section 12).

1. **The method** (`model/parts.csv`, `model/draft-part2.csv`, `model/ways_in.csv`): the triage steps, their questions, order and done-when.
2. **The model** (the data model and conceptual model): what has to be held, keyed and related for the steps to be answered.
3. **The supply of data** (the supply map): where each field comes from. The views are the demand side; the supply map is the supply side. Designing views supplies no data.
4. **The views and the supervisor's report**: what a person reads. Their fit can only be judged on real incidents.
5. **Evidence and its environment.** Everything here was built on a public sample application. A result on eShop is evidence about eShop, never a fact about the systems you can reach.
6. **Who judges what.** The person who directs the work supplies **judgment**: whether it fits how incidents really run, scope, cost, and what an agent may decide or do on a real system. Sessions do the **engineering**: whether a claim is true, whether a design holds, what the code or data shows. Do not ask a person for content a session can read. Hedged input ("off the cuff", "a perspective", "I think") is a working assumption, not a decision: build toward it, record it as unconfirmed, and never promote it. A verdict and a gap list give a person nothing to judge; show the model, the same model filled from an instance, and the questions answered on it.

## 3. Settled decisions, working assumptions, open questions

**Settled decision** = decided, with its reason; not reopened by a later finding without bringing it back to whoever directs the work. **Working assumption** = held to build on, with what would confirm or drop it. **Open question** = not decided. Seed your decisions log from these (CONTINUATION.md, step 6), keeping the three kinds apart.

**These decisions are the previous team's; whoever directs the work now may reopen any of them.** "Decided by" says whose call each was: the person who directed the work (judgment: fit, scope, cost) or the engineering team (a design or sequencing call made in the course of the work).

### Settled design decisions

| # | Decision | Reason | Decided by |
|---|---|---|---|
| D1 | Harm is judged on **business cases**; a failure count is an event, not yet an incident. | ITIL separates events from incidents; a service-health number says nothing about whether any case is harmed | the person directing the work |
| D2 | The method is held to the **general form** of service impact analysis (work from the business impact down) and model-based diagnosis (reason over a model of the system's parts and their failure modes, test hypotheses against observations, report what the model cannot explain). "Fits the general form" means: each triage step maps onto a step of that form, and any step that does not is named as an extension with its reason. Status: the mapping is drafted step by step in the `source` column of `parts.csv` and `draft-part2.csv` (each row cites the field practice it follows and marks its own additions "Ours"; section 8 summarises; harm counted on cases and the impact statement are the named extensions); it has not been checked against a published account of either (T3.2). | A method that departs from the field's general form needs a reason for each departure, or it is reinventing the field | the person directing the work |
| D3 | **Remediation of affected cases is after the incident, not a stage of it.** The incident ends when harm is stopped and service restored; repairing harmed cases is separate business work. The harm window is measured in those two parts. | Matches ITIL's and Google's incident lifecycles, which stop at restored service; case repair is ordinary business practice (exception queues, reconciliation), not incident response | the person directing the work |
| D4 | **Scope: any incident, of any severity**, not only major incidents and not only incidents on a business flow (D18). | Severity changes how the response is coordinated (a dedicated team, stakeholder updates), not the triage questions or the mechanisms | the person directing the work |
| D5 | Every model's readiness is stated **per level** (conceptual, logical, physical, external) as drafted, reviewed or walked; never "done" on a review alone. | A review shows coherence, not usefulness; only a walked case validates | the person directing the work |
| D6 | Five ways in are walked; "technical staff notice" and "a change is suspected" are not. | The person directing the work ruled two more walks after the first three, not four. The engineering team chose which two against coverage of the model: a business check (a wrong outcome, the one kind of harm not yet walked) and a dependency notice (a fault outside the flow's own code, at its edge). It judged the other two the least new to the model: "technical staff notice" is walk 01 with a person in place of the alert, and "a change is suspected" lands on change records, which are held outside the model. The other two are recorded as untested, not as working | the person directing the work |
| D7 | Seven partly walked questions are closed as **known model gaps**, not walked further (section 14). | Each is a known gap; walking it on invented data would not settle it | the person directing the work |
| D8 | Tests use scenarios, published postmortems or past incidents, **not injected faults**. | The questions are about reasoning from evidence; breaking a system adds cost without testing that | the person directing the work |
| D9 | Each view row is written as the kind spelled out, then the thing's name, its code in small type; no bare codes. | A reader new to the register cannot decode a bare code | the person directing the work |
| D10 | A view counts as done once it passes five checks (`model/VIEWS-DONE.md`), re-judged each time they are used; stage 5 is done when the views can run a facilitated tabletop, not production. | The bar is the next test, not the final tool | the person directing the work |
| D11 | **Each view's form follows its job** (orient, assess, locate, investigate, decide, communicate), not one shared form for all views. | Each job has an established form (section 11); one form for all would fit none | the person directing the work |
| D12 | **Nine views**, grouped so that steps share a view only when the responder looks at the same subject. Alternatives rejected: one view per step (steps 3 to 6 would redraw the same cases), one page with everything (hides which data each task needs), one per method part (Part 2 alone looks at four subjects), one per signal layer (steps need more than one layer). | `model/VIEWS-README.md`, "Why this grouping" and "Alternatives considered" | the engineering team |
| D13 | **No more invented-scenario tabletops on the sample application.** Further rounds use real past incidents, published postmortems, or a case posed on a real flow (A5). | One clean invented scenario already showed what such runs can show on the sample application; more would test the scenario writer, not the method | the engineering team |
| D14 | The supply map was done before the tabletop. | A tabletop needs to know which readings could exist at all | the person directing the work |
| D15 | Severity is **assumed, not modelled**: the model holds a link to the organisation's own severity scheme (reference data, held elsewhere) and does not define one. | Severity schemes are organisation-specific; eShop has none; inventing one would be a value passed off as real (INQUIRY T1.3) | the engineering team |
| D16 | `Subscription.party_id` **is added** to the logical model (logical change 4 in `model/CONCEPTUAL-README.md`), with changes 1 to 7, which the walks back; changes 8 to 10 are held until a walk exercises them. | It is the only route from a supplier to the flows that depend on it (walk 05, asked from the supplier); the walk-backed changes were applied together as one step, not piecemeal | the engineering team |
| D17 | Completeness of a model's questions is checked by an independent reviewer, not by the person judging fit. | Completeness is engineering; fit is judgment (section 2, concern 6) | the person directing the work |
| D18 | **Incident-first.** Every incident is worked through practice the field already uses; what is known about a business flow is a layer added where the incident touches one. | Most of incident response is the same for every incident; a method that starts only from a modelled flow leaves most incidents outside it | the person directing the work |
| D19 | **The method proposes; the incident process decides.** Priority, and whether to declare and escalate, are proposed from the harm found; the incident process decides them. Left with existing processes: building alerts and reducing alert noise (the method names what nothing was watching, for them); deciding priority and declaring; investigating and containing security incidents (the impact statement still applies); repairing cases already harmed (D3). | Those decisions and practices already have owners and processes; the method adds evidence to them rather than replacing them | the person directing the work |
| D20 | **An incident that touches no business flow** gets the general practice and a recorded "no flow"; it is not a dead end, and there is nothing to build for it. | The general practice still applies; the record shows how often incidents fall outside any flow | the person directing the work |
| D21 | **A flow with no flow model:** business context (which cases, which step, which component, how it fails) is worked out from the incident's evidence and the code, marked as worked out, and kept; what cannot be worked out in the time the incident allows is said so and left for afterwards. | Flow models then grow from the incidents that need them, rather than waiting for every flow to be mapped first | the person directing the work |

### Working assumptions

| # | Assumption | Reason | What would confirm or drop it |
|---|---|---|---|
| A1 | An AI agent is the responder; a person supervises it through a report per triage step and drills into the views to question and challenge. | The views were built for a human responder; supervision of an agent is the likelier use | A replay with a real supervisor (INQUIRY T2.3, T2.4) |
| A2 | The supervisor's report must make obvious what to read, and be structured. | Tabletop 01 finding 20: prose entries left the supervisor nothing to judge | The report designed on a replayed incident and judged by a supervisor |
| A3 | People already trace from business harm to fault implicitly on most incidents; the method makes the trace explicit. | It explains why the parts are established practice and the whole is not published | A published account of the whole trace (T3.2, optional) or observation of real incident timelines |
| A4 | A finding can be true but not worth acting on; the data model must not grow past good enough. | Models grow by accretion of true findings | Holds as long as the relevance test (section 12) keeps the model small without missing decisions |
| A5 | Test options rank by cost: a posed scenario (minutes), a published postmortem (an hour), a real past low-severity incident replayed with the evidence of the time, running the sample application with telemetry (most; eventually, not on the critical path). | Cheapest test that can fail first | The first replay shows whether it is enough |
| A6 | The views are easier to follow than before, not done; a reader new to them needs the model's hierarchy and its terms; showing beats telling; an example everyone knows (an order flow) teaches best. | Reading feedback on the views | Fit judged on a replayed incident |
| A7 | The package's artifacts plus this reasoning are enough to continue the work without the people who built it. | The frame is written down here | The first session's delta report (CONTINUATION.md, step 2) |

### Open questions

- Should a part's criticality feed incident priority? (INQUIRY T1.4)
- What does each of the three outcomes mean operationally here (for example: impact stated within a set time, in cases and counts; a silent business failure still seen; restored sooner by how much)? (INQUIRY T1.13)
- One page or nine screens for the views? (`model/VIEWS-README.md`, open question 1)

## 4. Why this method, against the alternatives

**The options** `[judgment]`: (1) monitoring platforms as they come (service-centric); (2) a platform's business layer, configured; (3) an AI agent given the alert, reading telemetry, logs and code on demand; (4) a business-flow model built in advance (the stage kit's register) with its measures, alerts and runbooks, worked by this method; (5) combinations.

**Triage always uses a model of the flow; the choice is when it is built.** A model built at design time (option 4) is there at the first step; a model built at incident time (option 3) is reconstructed from code and telemetry under time pressure. `[judgment]`

**Outputs are not outcomes.** A mapped flow with measures, alerts and dashboards counts only if it shortens the incident's phases. `[judgment]`

**Reach by layer** `[judgment]`, untested: layer 1 is service-centric (platform defaults); layer 2 adds method on the spot (read the code around the failing part and place it in the flow); layer 3 adds a stored flow model. The worked-out path (D21) is layer 2 with its results kept, so layer 3 grows from the incidents that need it.

| Starting point | Layer 1 | Layer 2 | Layer 3 |
|---|---|---|---|
| "What is the health of flow X?" | Services only; green does not mean the flow is healthy | Which services the flow uses | Cases moving through each stage, held and for how long |
| An error or a rate or duration change on a component | Component, since when, what changed, roll back | Which step and stage it serves; which business outcome is at risk | Cases, value, stranded or recovering, failure mode, remedy, cases to repair |
| A business symptom with no service unhealthy | Often nothing to start from | A slow, unchecked guess from the code | A measure and a stage to start in, tests in order |

| Question | Least layer that answers it |
|---|---|
| Detect a loud technical failure | 1 |
| Detect a silent business failure | 3 |
| How bad, in cases, money and who | 3 |
| Act now or wait (will stuck cases clear by themselves?) | 3 |
| Where: component | 1 |
| Where: step and stage | 2 |
| What changed | 1 |
| Generic fix (roll back, fail over) | 1 |
| Specific remedy, and what not to do | 3 |
| Harm stopped, for business cases | 3 |
| Cases repaired | 3 |

**Reading, by failure kind:** loud technical failures reach mitigation at layer 1; silent business failures need layer 3 from the first step. So the method is expected to add least on a loud, change-caused fault (which is what tabletop 01 was, section 13) and most where nothing technical alerts. Choose replay incidents by failure kind with this in mind (CONTINUATION.md, step 3). Where an AI triage surface already exists (INQUIRY T1.5), it is context: note where it sits in this table. Positioning the method against it is not a line of work unless the person directing the work asks for it.

**What the method adds on a round:** run the same incident with and without the method, yours to run if it needs nothing from the person directing the work and touches nothing they control, otherwise proposed with its cost (CONTINUATION.md, step 5). Judging the other options (platforms, an existing surface) by the same test is later, and only if the person directing the work asks for it. The test: replay past incidents with the evidence frozen as it existed at each moment. For each option, record when it produced a correct impact assessment, the fault's location, the mitigation, and the list of affected cases; score each against what actually happened. Nothing is broken on purpose. `[judgment]`

## 5. The references the reasoning stands on

Each marked **read** (from the source) or **recalled** (from published practice, not re-read). A recalled reference is a pointer: read it before relying on it.

| Reference | Used for | Status |
|---|---|---|
| ANSI/X3/SPARC three-schema architecture (1975): conceptual, logical, physical, external levels | The four levels each model is reported at | recalled |
| Grüninger & Fox, "Methodology for the design and evaluation of ontologies" (1995): competency questions | The questions a model must answer, used to design and judge it | recalled |
| Jacobson et al., *The Unified Software Development Process* (1999): use-case realization | The walk: one scenario traced step by step through the model | recalled |
| Service impact analysis (business-service-down incident analysis, as in ITIL 4 service configuration management) | The approach's general form (D2) | recalled |
| Model-based diagnosis (Reiter 1987; de Kleer & Williams 1987) | The mechanism's general form (D2) | recalled |
| YAGNI; value of information (Howard 1966); competency questions as scope boundary | The relevance test (section 12) | recalled |
| AXELOS, ITIL 4 practice guides: Incident Management; Monitoring and Event Management (2020) | Event against incident; impact, urgency, priority | read, from secondary sources and the guide |
| Beyer et al., *Site Reliability Engineering* (2016), ch. 6, 12, 14; *The Site Reliability Workbook* (2018), ch. 9; Chan & Cooper, "Debugging Incidents in Google's Distributed Systems", ACM Queue 18(2), 2020 | Part 2's narrowing; the incident-stage questions; ways in | read |
| OpenTelemetry semantic conventions | What telemetry already carries; only a case id and a case's outcome at a step would be new | read |
| Kepner & Tregoe, *The New Rational Manager* (1981); ICS Form 201; the SRE incident state document; process-mining case views (van der Aalst); ITIL impact by urgency | The forms each view's layout follows (`model/view-forms.csv`) | recalled |
| DAMA-DMBOK (2nd ed., 2017): system of record, source to target | The supply map's framing | recalled |
| HSEEP (US DHS, 2020): exercise control, players, facilitator, simulation cell | Tabletop roles | recalled |
| Sheridan, supervisory control (1992); human on the loop | Reading A1: views become drill-down, a report becomes central | recalled |
| FMEA (IEC 60812) | Failure modes with their tests | recalled |
| Davidovič, *Incident Metrics in SRE* (O'Reilly, 2021); the VOID reports | Why incidents are timed one by one, not averaged | recalled |

## 6. Purpose detail, and what has met real data

- A failure count is an event, not yet an incident: a flow dashboard showing only failures says nothing until someone asks whether any business case is harmed. `[judgment]`
- Who carries out the work (an agent, people, both) is the approach, not the intent. Nothing assumes an agent acts on a system. `[assumption]`
- **Nothing here has met real data.** The method, data model, views, supply map and impact statement form were built and tested only on eShop with invented incidents. `[checked]`

## 7. The model levels, and where each stands

Readiness words: drafted, reviewed, walked.

| Model | Conceptual | Logical | Physical | External |
|---|---|---|---|---|
| Triage method (Part 1, Part 2) | reviewed | drafted at the grain of "what each step needs" (`model/draft-part2-needs.csv`); fields come from the data model | none | the views |
| Triage data model | reviewed (19 concepts, 47 relationships; `model/CONCEPTUAL-README.md`) | `[walked on a sample case]` five times, each walk reviewed; 56 entities, 255 attributes, 88 relationships; checker passes `[checked]` | eShop only (`model/triage-data-model-eshop.csv`, 706 rows) | nine views, reviewed; good enough for a facilitated tabletop, not for production |
| Supply map | reviewed | 247 rows, one per field; checker passes `[checked]` | names kinds of system of record, not real systems | n/a |
| Impact statement form | reviewed | terms and value lists; no keys | the statement has no store | three forms (update, resolution, postmortem) `[drafted]` |

The conceptual model was derived after the logical one, then reviewed; ten logical changes it implies are listed and **not applied** (`model/CONCEPTUAL-README.md`, "Logical model changes this implies"). `[reviewed]`

**eShop and the stage kit.** eShop is Microsoft's public reference online shop. The **stage kit** is a Claude Code skill for taking a business flow from code to measures, alerts and runbooks (business flow observability); its worked example maps eShop into a **register** (flows, stages, steps, parts, failure modes, measures). The walks, the eShop mapping and the views page are built on that register. The page builder and `tabletop/01-change-suspected/fill_prep.py` find it as described in INQUIRY T1.12. `[recalled — verify]` that the stage kit is installed where you work.

## 8. The triage method

Files: `model/parts.csv` (Part 1), `model/draft-part2.csv` (Part 2), `model/ways_in.csv`. Each step row carries its question, what it does, what it takes in and produces, its done-when and its sources.

**Part 1, "Is anyone harmed?"** Steps 0 Place it on the business flow; 1 State the expectation (who counts on it, satisfied when, a bound only if someone states one); 2 Rule out no harm (already known, expected, recovered by itself judged on the cases); 3 Confirm harm on cases; 4 Find the harm window; 5 Size it; 6 Judge urgency; 7 Set priority; 8 Communicate; S Escalate and declare (a standing check). `[reviewed]` Steps 7 and S produce a proposal from the harm found; the incident process decides (D19).

**Step 0 when there is no flow model to place on** `[drafted]`: if the incident touches no business flow, step 0 records "no flow" and the incident continues on the general practice (D20); if it touches a flow with no flow model, step 0 works out the business context from the incident's evidence and the code, marks it as worked out, and keeps it (D21).

**Part 2, "Where is the fault?"** 2.0 Describe the symptom; 2.1 What changed; 2.2 Where the part sits against the flow's span (upstream, within, downstream) and who runs it; 2.3 Run the known tests (every known failure mode at the placed steps, not just until one matches); 2.4 Search the flow level by level; 2.5 Test each hypothesis; 2.6 State the location; 2.7 Hand on the cause to problem management; 2.A Act on what is known (standing check); 2.S Escalate and widen (standing check). `[reviewed]`

**Part 3, stop the harm, does not exist yet.** Every walk marked it missing. `[checked]`

**Ways in** (how evidence first arrives): a monitor reports it; an affected party reports it; technical staff notice; a supplier, partner or dependency gives notice; a change is suspected; a business check finds mismatches after the fact; someone asks for the health of a flow. Each places in its own direction: up from a part to harm, or down from harm to the fault. Five are walked; two are not (D6). `[reviewed]` Why these seven: five are the sources of incidents named in ITIL's incident and event practices and Google SRE's detection (`model/ways_in.csv`, `source` column), and two are added because they start triage from a place none of those does (a business check starts from harmed cases found after the fact; a health question starts from a flow with no symptom yet). Why exactly seven and no others: reason not recorded. `[judgment]`

**Why it is shaped so** `[judgment]`, each with its source in the step rows:
- Harm is judged on business cases (D1). `[recalled — verify]` for the ITIL wording.
- Part 1 and Part 2 are separate because "is anyone harmed and how badly" and "where is the fault" are different questions answered from different evidence; Part 2's narrowing follows Google SRE's troubleshooting and its incident-stage questions. `[recalled — verify]`
- Step 2.2 asks whether the fault is inside or outside the flow's span before searching inside: it guards against searching a healthy flow when the shortfall is upstream of it. `[judgment]`
- "A change is suspected" places the **symptom** first; the named change is one hypothesis among the changes found at 2.1, never the placement. From tabletop 01 finding 13, **not walked**: the responder refused that way in and chose "an affected party reports it", so the change-suspected way in was never exercised; the earlier rule (from the named change's part outward) leads to the named part, not the harm, and was replaced. `[judgment]`
- 2.3 runs every known test, because two failure modes can be at work at once and a ruled-out mode is evidence. From tabletop 01 finding 14; not yet walked. `[judgment]`
- Known gaps in the method itself `[reviewed]`: Part 1 and Part 2 run in sequence, not in parallel, and the direction a way in places from does not yet steer the search; health layers (system, application, business) are not explicit; roles are not defined; severity is assumed, not modelled (D15).

## 9. The data model's shape and key design rules

Files: `model/triage-data-model.csv` (attributes, with meaning, key, cardinality, the steps that use each, and in the `issue` column which open model gap a row belongs to), `model/triage-relationships.csv`, `model/STAGE-3-CLOSE.md` (current totals and the arrival and party design), `model/triage-superseded.csv` (old names the walks used).

- **A case needs an identity from its first event.** A surrogate case key, with the request id at the first event and the business id (an order number) once created as alternate keys. eShop has a request id but stores no link from it to the order; **the missing link is the gap, not a missing id**. Most runtime fields depend on this key. `[walked on a sample case]`
- **Arrival supertype.** Every way in is an arrival: one signal reaching triage. Subtypes alert, health question, report, business check, dependency notice; partial (two ways in have no subtype yet) and disjoint. An arrival may have no incident (an alert closed as an event at step 2). `Incident.opened_by` is stored; `Incident.way_in` is derived from it. Reason: one record shape for "what came in" lets every way in open the same views. `[reviewed]`
- **Party.** Who an arrival came from is a reference to a party (customer, partner or supplier, our own staff), not free text. Owner, on-call, who counts on an expectation, whose case it is, who fills an incident role and who holds a subscription are party keys too (logical changes 3, 4 and 5, applied with the other walk-backed changes as one step; D16). They began as free text because the change that introduced Party was scoped to arrivals (`model/STAGE-3-CLOSE.md`: "Neither was in scope here"). `[reviewed]`
- **Running record.** `IncidentEntry` holds each step's answer (step, what it says, who, when) on the incident; it is the timeline every incident tool keeps. The views should read it from the incident tool, not rebuild it. `[judgment]`
- **on_behalf_of.** A relayed report (a first-line team passing on what front-line staff hear) needs both the relayer (`Arrival.party_id`) and whom it speaks for (`Report.on_behalf_of`). `[assumption]` for how often reports arrive relayed (INQUIRY T2.1); `[drafted]` for the field.
- **Where a part sits and who runs it** are two fields: position against the flow's span (upstream, within, downstream) and run by (we, a third party). A third party's part can sit within our span. `[walked on a sample case]`
- **Affected and impacted are never mixed**; missing volume (fewer arrivals than normal) is neither until its cause is known (`IMPACT-STATEMENT-FORM.md`, the rules). `[reviewed]`
- Known model gap: nothing says one case **waits because of** another or a shared figure (cases held behind the harmed ones); the smallest carriers are named in `model/STAGE-3-CLOSE.md` and not added. `[reviewed]`

## 10. The supply map

File: `model/supply-map.csv`, explained in `model/SUPPLY-MAP-README.md`. One row per field: its **kind**, its **system of record**, the **method** that fills it, **when** it must exist, the **key needed** to join it, and whether its absence stalls a tabletop or only production.

- Five kinds `[reviewed]`: **design** (what the system is: flows, stages, parts, failure modes; from code and mapping), **reference** (held by other management systems: owner, on-call, criticality, configuration item, changes, known errors, severity scheme), **runtime** (emitted while the system runs), **recorded** (written by the responder during the incident), **computed** (from other fields).
- On eShop, of the 247 fields before logical changes 1 to 7 added eight: 52 exist, 3 computable, 47 held by another system, 3 proposed, 2 not emitted, 14 left blank, 126 missing. 86 would stall production, mostly because the views do not exist as software (53), the code records no case key and related facts (14), and business-check output is not taken in (11). `[checked]` (counted by `check_supply.py`); eShop figures, not those of any real environment.
- Six supply methods have nothing yet: mapping the links by hand; linking to the organisation's registers by key; taking in arrivals other than alerts; the views as a working record; instrumenting the case key; setting normal levels and objectives. `[reviewed]`
- The source-to-target and system-of-record framing is data-integration practice (DAMA-DMBOK). `[recalled — verify]`

## 11. The views and the forms they are drawn from

Files: `model/views.csv` and the `view-*.csv` files, `model/VIEWS-README.md`, `model/VIEWS-DONE.md`, `model/view-forms.csv`, `views-page.html`.

Nine views (D12): V0 the incident so far (shown at every step); V1 what came in; V2a the flow; V2b where the fault sits; V3 the cases; V4 what changed and what is known; V5 hypotheses and tests; V6 priority and people; V7 the impact statement. Each step's screen shows what the walks needed (at most 26 fields, median 16); the rest is one click away. `[reviewed]`

Each view's layout follows an established form for its job (D11): the SRE incident state document and the ICS 201 incident briefing for V0; the impact statement form for V1, V3 and V7; drill-down along the request path and the process-mining case view for V2a and V2b; a change timeline against the harm window for V4; Kepner-Tregoe is / is-not, then hypotheses, for V5; ITIL impact by urgency for V6. **These forms were recalled, not read**; `model/view-forms.csv` keeps each form's published parts apart from the adaptation. `[recalled — verify]`

A view is "done" for a facilitated tabletop when it passes five checks (D10). Fit to a real responder or supervisor is untested. `[reviewed]`

The views were built for a human responder. Under A1 they become the supervisor's drill-down, and a new surface, the supervisor's report, becomes central. `[assumption]`

## 12. The relevance test for findings

A finding changes the model, the views or the method only if (a) a triage step cannot answer its question without it, AND (b) it would change a decision (placement, priority, location, mitigation, what is said) in a realistic case. Otherwise it is logged, not modelled. Field terms: competency questions as the scope boundary; YAGNI; value of information. `[judgment]`, resting on A4.

## 13. What the tests showed, stated modestly

**Five walks** on eShop, one per way in walked (monitor from a part; flow-health question; party report; business check; dependency notice), each with invented conditions on the real code. They derived the data model; each step is marked holds, partly or breaks. Across walks the same gaps recur: no home for the impact statement, no fault location, no key from case events to steps, no flow edge, no severity, no baseline. `[walked on a sample case]` (`model/WALK-01-README.md` to `WALK-05-README.md`; walk rows in `model/walk-0*.csv`)

**Tabletop 01**, designed for the way in "a change is suspected", written by an agent with the true cause sealed from the facilitator; a fresh agent responded from the method and views with readings handed over by a controller. The responder chose a different way in ("an affected party reports it"), so the change-suspected way in was not exercised (finding 13). Result: true cause found, the decoy change refused, harm sized correctly, a mostly complete impact statement. **20 findings** in `tabletop/01-change-suspected/FINDINGS.md`: 17 during play, 18 and 19 from the paired run, and 20, central, on the supervisor's report (`DEBRIEF.md`). `[walked on a sample case]`

**Paired run.** A second agent with no method and no views, given only the arrival and the readings, found the same cause, refused the same rollback and sized the same harm, in fewer rounds. Its final report is `tabletop/01-change-suspected/run-B-report.md`; the comparison is in `DEBRIEF.md`. `[walked on a sample case]`

**Reading** `[judgment]`: on clean data, the method did not improve detection or speed; a capable agent does that alone. Tabletop 01 was a loud, change-caused fault, the kind where section 4 expects the method to add least. What it added was the **impact statement's form** (baseline, how each figure is known, what is not affected, where the fault sits) and the **discipline not to call harm over** before it is confirmed (the no-method run declared "resolved" on one reading). This is one invented scenario with clean data and is weak evidence either way. The method's value under messy, missing or contradictory data, and on silent business failures, is untested. Hence D13.

## 14. Deferred and open

**Deferred findings** from tabletop 01 (true, but no decision turned on them) `[judgment]`:
- An arrival has exactly one way in; a report that also names a suspected change had to drop one (finding 2).
- The channel an arrival came through (team chat, the incident tool, a phone call) is not held; it says who else has already seen it (finding 5).
- An expectation's bound names no one who stated or owns it, so an agreed objective cannot be told from a guess (finding 8).
- One run cannot separate the method's contribution from the responder's competence (finding 17).

Revisit each only if a real incident needs it.

**Model gaps closed as known, not walked** (D7) `[reviewed]`: callers and shared dependencies; whether a part is inside the flow's edge; what state, for whom, by when; how many should have arrived; whether the customer can see it; whether other cases wait behind the harmed ones; given a supplier, which flows, steps and hops need it.

**Open design item: the supervisor's report, and finding 20.** Under A1 the supervisor reads one report per triage step; the views are drill-down. The supervisor's moves after each step: continue, question, redirect, stop. A first version is generated on the tabletop page (`model/build_views_page.py`, the supervisor card) and reads "not stated" for most parts, because the running record holds each step's answer only as prose. Finding 20: each entry needs as fields its **evidence** (the readings and fields it rests on), **how sure**, **what is not known**, and any **decision point**. To be designed where fit can be judged against real supervisors and real incidents. `[assumption]` for the supervisor's needs (A2); `[drafted]` for the card.

**Other open items** `[judgment]`: the ten logical changes implied by the conceptual model; Part 3 (stop the harm); the arrival subtypes for "technical staff notice" and "a change is suspected"; a link from an incident to the changes suspected of causing it; whether the views should read the running record from the incident tool rather than store it; the fourth fault-locus value ("a third party's part within") in the impact statement form.

## 15. What the method is not

- Not a monitoring product, and not a replacement for an incident tool's record; the views are meant to read from systems that already hold the data. `[judgment]`
- Not the owner of alerting and alert noise, of deciding priority or declaring, of security investigation, or of repairing harmed cases; those stay with existing processes (D19).
- Not proven against any real organisation's data. `[checked]`
- Not finished: Part 3 (stop the harm) is missing, and the views are good enough for a facilitated exercise only. `[checked]`
- The parts are established practice; the combination (an incident method traced through a business-flow model down to telemetry and up to the impact statement) may be unpublished. No search for published work doing the whole trace has been run. `[judgment]`
