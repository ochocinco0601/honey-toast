# The method's external views

**Level:** building the method. These are the external views of the triage data model: what one responder sees, for one task, at each step. eShop is the worked instance. An external view is one user's view of the logical model for one task (ANSI/SPARC; `GLOSSARY.md`, "Conceptual, logical, physical and external levels").

**Status:** `[reviewed]`. Reviewed independently; every finding is fixed below, and the two competency walks the review ran were run again on the fixed views. Where each view stands is in `VIEWS-DONE.md`. Nothing here is built. The views are named, fed from the model and given a face; how they look is not designed yet.

**Files**, all written by `build_views.py` from the model and the walks, and checked by `check_views.py` (run `python -I build_views.py` then `python -I check_views.py`):

| File | One row per | What it holds |
|---|---|---|
| `views.csv` | view | task, steps, what it shows and what of that no attribute feeds, what each step records on it, its face and its fed_by, its gaps by kind |
| `view-steps.csv` | method step | its views, what it records, what the responder does next |
| `view-fields.csv` | view, step and attribute | the tier (face, one click, link), the walks whose way in puts it on the face, whether the step records it there, its gap kind |
| `view-shows.csv` | phrase a view promises | the attributes that feed it, or why none does |
| `view-ways-in.csv` | way in | the walk that tested it, what holds its arrival, the view it opens on and the views it moves to at step 0 |

## The nine views

| View | Name | Steps | The subject the responder looks at |
|---|---|---|---|
| V0 | The incident so far | every step | The incident's running record: status, how it came in, priority, roles, and a timeline of arrivals, step answers, status changes and messages sent |
| V1 | What came in | 0 | The arrival, in its own form |
| V2a | The flow | 0, 1 | The business flow: stages, steps, edges, what is counted on at a stage |
| V2b | Where the fault sits | 2.2, 2.4 | The technical path: parts, calls, hops, health, where a part sits and who runs it |
| V3 | The cases | 0, 2, 3, 4, 5, 6, 2.0 | The cases at the placed steps, counted against normal |
| V4 | What changed and what is known | 0, 2, 2.1 | The service management records around the start time |
| V5 | Hypotheses and tests | 2.3, 2.5, 2.6, 2.7, 2.A | The failure modes, their tests and results, the location |
| V6 | Priority and people | 7, S, 2.S | Priority, scheme, roles, owners |
| V7 | The impact statement | 8 | The message, and the answer owed to whoever came in |

V0 is shown beside every step. A responder at step 7 reads there what steps 0 to 6 concluded, without opening their views again. It is the header and timeline that every incident tool recalled is built around (incident.io, PagerDuty, FireHydrant [recalled]).

## Why this grouping

Steps share a view only when the responder looks at the same subject to answer them. Steps 3 to 6 and 2.0 all read the same cases. Step 2.0 is Kepner-Tregoe IS / IS NOT on those cases, so it belongs with them.

V2 was one view and is now two. Steps 0 and 1 read the business flow: stages, steps and expectations. Steps 2.2 and 2.4 read the technical topology: parts, calls, hops, where a part sits and who runs it. The subject is related but the task and the entities differ, the split between SLO journey views and service maps in the tools recalled. They are linked by the step the search starts from.

Step 0 takes the views its way in opens (below). For a report or a check, placing the case needs its state and stage, which only V3 holds, so V3 serves step 0. For a suspected change, V4 does.

Step 2 takes two views. Its "already known", "expected" and "within the objective" checks read records (V4). Its "recovered by itself" check is judged on the cases (`parts.csv`), so it reads V3.

## What is on the screen: three tiers

The first draft gave each view its `fed_by` only: every attribute of every entity it shows that a step it serves uses. That is the model projected onto a set of steps, not a view, and a screen built from it shows everything (V3 had 116 attributes). The rule a view's screen follows is now built in (`view-fields.csv`):

1. **Face, on the screen.** An attribute is on the face of a view for a step if a walk row for that step names it in `data_needed`, or the step records it there. A relationship entry `A>B` names the attribute that says which B: A's own column pointing at B (`Step.stage_id` for `Step>Stage`), else the association's column (`MoveComponent.component_id` for `Move>Component`), else B's single key (`related_ids` in `build_views.py`). Before views check 2 these entries were dropped, so a stage or a move's parts named only through a relationship never reached the face. Each face row names the walks that put it there, so a way in's panels (a check's findings, subscription posts, the report) show only when that way in applies. At step 0 a way in's attributes go only on the views it opens (`view-ways-in.csv`).
2. **One click away.** The rest of `fed_by` that the step uses: the other attributes of the entities the face shows.
3. **Link.** A reference (a foreign key, or an identifier: `id`, `*_id`, `*_key`) that no walk names. Keys are not content; they are how the responder follows a link.

V0's face is fixed: its header and timeline (`V0_FACE` in `build_views.py`) at every step. An attribute a step names or records goes on V0's face only when no other view of the step has it. V7's face at step 8 is fixed in part too: the statement itself (`ImpactStatement.impacted`, `window_start`, `fault_locus`, `Communication.statement_id`; `V7_FACE`) for every way in, since the statement is the view's subject whichever walk named its fields.

Step 2.1 asks what changed in "the part, its dependencies or its traffic". No walk row named a traffic field there, so `STEP_NEEDS` adds `MeasureObservation.value`, `Stage.expected_arrivals` and `Baseline.method` at 2.1 (the model's `used_by_steps` now lists 2.1 for them), and V4 takes them as `EXTRA` so 2.1 can rule traffic in or out on V4 without opening V3. Views check 2 found this.

The result, face against `fed_by` per view: V0 18/35, V1 37/45, V2a 51/60, V2b 31/54, V3 109/143, V4 20/42, V5 43/57, V6 15/27, V7 21/29. The face counts are unions over steps and ways in. Per view, step and way in the face is at most 26 attributes, median 16 (22 and 15 before relationship entries reached the face). Walk 03 at step 3 has 10 on V3.

**Fed by.** A view's `fed_by` is every model attribute whose entity the view shows and that a step it serves uses (`used_by_steps`), names (a walk's `data_needed`) or records. Two exceptions:

- An attribute marked "every step" in the model (`Role.name`, `Role.duty`, `Incident.status`, `IncidentEntry`) is fed to V0 only, the view shown at every step.
- `EXTRA` adds attributes no step names: `CheckFinding`'s keys on V1, so a check's findings can be listed; `Role.name` and `Role.duty` on V6, so the roles can be named where they are filled; the three traffic fields on V4, for step 2.1. `views.csv`'s `extra` column says so.

243 of 247 attributes are reachable from a view. The four that are not are `OutcomeTerm.id` and the keys of `OutcomeComparison`, with no `used_by_steps`.

**What each step records.** `view-steps.csv`'s `writes` names the stored attributes each step records, and `views.csv`'s `records` names those that land on each view. Every step records its answer in the running record (`IncidentEntry`: the step, what it says, who, when). Beyond that, for example: step 3 marks harm (`IncidentCase.harm`, `harm_as_of`) on V3; step 7 sets the priority on V6; 2.5 records the result and the cases explained on V5; 2.6 the location on V5; steps 0, 2 and 2.A change the status on V0. A step's answer that has no attribute of its own, such as 2.2's position or 2.4's search path, lives in its entry on V0.

**What a view promises.** `view-shows.csv` lists each phrase of a view's `shows` with the attributes that feed it. Phrases nothing feeds are in `views.csv`'s `shows_unfed`, each with its reason: V1, what technical staff looked at and the change named (no subtype); V2b, the search path (kept on V0); V4, open incidents on the parts and planned events (model gaps), and items tested and records searched (kept on V0); V5, how sure the location is (model gap); V7, what is not affected, the figures' basis and the next update (not marked used at step 8; no attribute for the next update).

**Gaps, by kind.** A gap is a `fed_by` attribute the eShop mapping's walk rows mark as one of three kinds. The kinds are kept apart because they mean different things:

- **No store** (missing, not emitted): the model's store does not exist in eShop. A real gap.
- **Not stated** (blank in eShop): the store exists and is empty. For `Expectation.objective` and `Stage.time_limit` the walks call that a correct result where no one states a bound. It is a finding about the business, not about the view.
- **Proposed only** (exists (proposed)): the value is a proposal with no source, such as `Expectation.satisfied_when`. The keys to a party that replaced the proposed text owner, on-call and who counts on an expectation (`Component.owner_party_id`, `Component.on_call_party_id`, `Expectation.party_id`) are no store: the register's proposal is text, and no party is held.

"(some walks)" means only some walks' rows say so. The stage 3 close's scenario rows are not counted as walks; an attribute that only a close maps is marked "(no walk)". Gaps per view, no store / not stated / proposed only (from `views.csv`): V0 24/0/0, V1 33/1/0, V2a 20/3/3, V2b 17/0/0, V3 69/7/3, V4 19/4/0, V5 26/7/0, V6 21/2/0, V7 20/1/0. The ones that matter most: in V1 the arrival and its kind are not held, so no way in can be logged; V0's running record has no store; V3 has no store for which cases an incident covers (`IncidentCase`), and no baseline; V6 has no severity scheme link; V7 has no store for the statement.

## Model additions

The review found no home for the running record. The model gained `Incident.status` and an entity `IncidentEntry`: one dated entry per step answer or status change, with the step it answers, what it says, the status it sets, when and by whom (a `Party`). The timeline V0 shows is those entries merged with the incident's arrivals (`Arrival.arrived_at`) and messages (`Communication.sent_at`). found_by "stage 5 views review"; `check_model.py` checks these rows as a close of their own.

**Model additions:** new entities 1, new attributes 9, 2 relationships, 9 mapping rows: missing 8, elsewhere 1.

In eShop, `Incident.status` is held by the incident record, in that tool's own values; the entries are held nowhere (the incident record keeps free notes, `Incident.notes`).

### Open model gap: a hypothesis's result is free text

Found by views check 2 on V5, walk 03 step 2.5. Not added; recorded here so the next model change decides it. Step 2.5 records each hypothesis as ruled in, out or open, with its test and what the test showed. The model holds that only as text in `Incident.notes`; only a ruled-in mode has a field (`IncidentCase.failure_mode_id`). V5 carries the answer, but through free text, the pattern the walk 03 step 3 revision moved away from. Candidate: a hypothesis or test-result record (failure mode, test run, result in / out / open, as of), one per incident and mode.

## What each way in opens on

Every way in in `ways_in.csv` opens on a named view (`view-ways-in.csv`). V0 is beside every one.

| Way in (walk) | Its arrival is held as | Opens on | Then, at step 0 |
|---|---|---|---|
| A monitor reports it (walk 01) | Alert | V1: the alert | V2a: every step the alert's part serves (up from the part) |
| Someone asks for the health of a flow (walk 02) | HealthQuestion | V1 logs the question | V2a on the flow named (down from the flow); its stages' health is read on V2b, from step 2.4 |
| An affected party reports it (walk 03) | Report | V1: the report and the case it names | V3 places the case (its state and stage), then out to the others in its state; V2a marks its step |
| A business check finds mismatches (walk 04) | BusinessCheck | V1: the check's findings | V3 on the items and cases the findings name; V2a marks their steps |
| A supplier, partner or dependency gives notice (walk 05) | DependencyNotice | V1: the notice | V2a at the part it is matched to, and every step that part serves (out from the dependency) |
| Technical staff notice (no walk, untested) | Arrival only: no subtype holds what they looked at | V1: who and when | V2a from what they looked at, up to the step |
| A change is suspected (no walk, untested) | Arrival only: no subtype holds the change named | V1 | The symptom first: V3 places the cases the arrival describes (their state and stage), V2a marks their steps; the change named is one hypothesis for 2.1 (V4), not the placement |

The two untested ways in have no walk, so no face is derived for them. Their views hold what the model feeds; nothing has checked that a responder can place them. `Change` is not marked as used at step 0 in the model, so V4 at step 0 offers the change records only one click away.

## Competency walks, run again on the fixed views

The review ran two walks against the first draft and found both answered only in part. Each is run again here, on the step's view and V0 beside it, from `view-fields.csv` and the walk rows.

### Walk 03, step 3, "Are business cases harmed?", on V3 and V0

The walk's answer: "4931 harmed on its reporter's word only; on the record it and the other 36 in Paid are undetermined; none can be called late."

On V3's face for this way in (10 attributes): `Case.last_state` and `waiting_since` (4931 in Paid since 11 Dec 09:14); `Measure.id`, `form`, `watched`, `counted_how` and `MeasureObservation.value` (M14: 37 in Paid, the oldest since 4 Dec, not watched, so it could not have fired); `Stage.time_limit` ('not stated' for ST3); `IncidentCase.harm` and `harm_as_of`, where the step records "undetermined as of 16:20" (no store). The baseline is one click away (no store). Check findings, subscription posts and outcome comparisons are not on the face for this way in.

What the review found missing:
- (a) `Expectation.satisfied_when` ("e4 is met only at Shipped"). It is still not on V3. It is on V0, in step 1's entry: "e4 (ST3): the customer; met only at Shipped; bound not stated". **Resolved through the running record.**
- (b) The basis "on its reporter's word". V0's timeline shows the arrival that opened the incident: kind "an affected party reports it", from whom, at what time, and step 0's entry placing order 4931 from it. **Resolved.** The report's own words stay on V1, which the step does not need.
- (c) The noise. 10 attributes on the face, against 116 before. **Resolved.**

**Verdict: answers.** The review counted (a) resolved through step 1's free-text entry, but a fact kept only as free text is the pattern the walks found fails, so `Expectation.satisfied_when` and `objective` are now on V3's face at step 3 (`STEP_NEEDS` in `build_views.py`, from parts.csv step 3's "not meeting the expectation"). eShop: satisfied_when proposed only; objective not stated. In eShop today the running record has no store, so the responder carries it in their head.

### Walk 05, step 2.2, "Where does the faulty part sit against the flow's span, and who runs it?", on V2b and V0

The walk's answer: "At the third party, on its answers; within the flow's span, run by a third party."

On V2b's face for this way in (9 attributes): `Flow.starts_at` and `ends_at` (F1 from the order written to delivered); `Hop.kind` and `callee_id` (hop 3 of L12 and L14 calls S18); `MeasureObservation.value` (M79: 7 server errors from 13:06); `ComponentFlow.position` and `run_by` (no store: a person reads them off the map); `Subscription.is_third_party` (no store); `ImpactStatement.fault_locus` (derived; no store).

What the review found missing:
- (a) The notice itself. V0's timeline shows the arrival (kind: a dependency gives notice; the sender; 13:40) and step 0's entry ("degraded service from 13:00", matched to S18). **Resolved through the running record.** The notice's own words and `says_from` stay on V1 and V4.
- (b) Nowhere to record the answer. Step 2.2 records its entry on V0, and `fault_locus`, which the walk names, is on V2b's face. **Resolved.**
- (c) Who runs the part varies by subscription. Still only `Subscription.is_third_party` can say it, and it has no store; `ComponentFlow.run_by` holds one value per part and flow. **Not resolved: a model gap, not a view gap**, already named in walk 05.

**Verdict: answers**, with (c) open in the model. The structure to judge "within" is on the face, the evidence that started the incident is beside it, and the answer has a place.

## Alternatives considered

- **One view per step (20).** Rejected. Steps 3 to 6 would each redraw the same cases, and the responder would move between near-identical screens.
- **One incident page with everything (1).** This is the industry's shape: incident.io, PagerDuty and FireHydrant each have one incident page with a header and a timeline [recalled]. Rejected as the unit of design, because it hides which data each task needs. The first draft also set aside its header and timeline as layout. They are content, and are now V0. The other views can still be panels or tabs of one page. That is a layout choice for later.
- **One view per part of the method (2 or 3).** Rejected. Part 2 alone looks at four subjects: the flow's topology, the records, the failure modes and the cases.
- **One view per layer (System, Application, Business Health, Business Impact).** Rejected. Steps need more than one layer. For example, step 3 compares a Business Health count with an Application count.

## Reuse

- V7 is the impact statement as `IMPACT-STATEMENT-FORM.md` defines it. The view adds only who was sent it, and the answer to the reporter, asker or sender.
- V3's terms (affected, impacted, missing volume, baseline, figure basis) are `IMPACT-STATEMENT-FORM.md`'s.
- V2a and V2b draw on capability map views. That map is drawn at design time and shows no live reading. The views add a live health reading and the steps the signal touches. They are a design here, not a change to the stage kit.
- V5's tests are the stage kit's runbook per alert, read per failure mode.

All prior art in `views.csv` is recalled, not fetched.

## How each view is laid out

Each view is arranged for its job, not by the logical model's entities. Its layout starts from an established form for that job, and three design checks then refine it: a dashboard evaluation in design mode, form chosen by the job to be done, and a five-second test on the render. `view-forms.csv` records each form as published, apart from what we did with it. `view-layouts.csv` gives each view's sections in order, which face fields go in each, and why each section is there and in that place. The builder refuses to write the page unless every face field of a view sits in exactly one section and every named form is in `view-forms.csv`.

**The forms are recalled, not read**, except the impact statement form and the method's own steps, which are in this package. Check them against their published sources (sre.google, fema.gov, Kepner-Tregoe material, the ITIL 4 practice guides, Gregg and van der Aalst).

| View | Job | Form | Sections, in order |
|---|---|---|---|
| V0 | orient | SRE incident state document; ICS 201 | where it stands now; who is on it; what each step concluded; what came in and when; who has been told |
| V1 | assess | impact statement standard, element 1 | what came in; what it says is affected; already part of an incident? |
| V2a | locate | drill-down analysis, top down | what is being placed; the flow; the stage; the step; the move and its hops; the part; what is counted on there |
| V2b | locate | drill-down analysis; process-mining case view | the flow's span; the step and where cases stopped; the hops; the part; what shows it; what the descent finds |
| V3 | assess | evidence for the impact statement, in its element order | harmed?; what customers cannot do; what should have happened; how many, against normal; since when; not affected, and worth what; how each figure is known; will they clear by themselves?; where these cases sit on the flow |
| V4 | investigate | change timeline | changes around the start; the parts searched; was traffic as usual?; what a partner or a check says; known errors; would it recover on its own? |
| V5 | investigate | Kepner-Tregoe problem analysis | the problem: what, where, when, how many; each hypothesis and its test; what each test found; which cases each explains; where exactly; what stops it; handed to problem management |
| V6 | decide | ITIL impact and urgency matrix; major incident declaration | impact; priority; is it major?; who runs the part; who is pulled in |
| V7 | communicate | impact statement standard, as is | the impact statement; what the customer sees; who asked and what we answer; who has been told; who to ask about the part |

### Form needs, not on face

A form calls for these and the view's face lacks them. None was added. Each needs its own decision, because adding one changes the face and its checks.

- **V0:** the state document's one-line summary and action items; ICS 201's current objectives. (`Incident.notes` exists in the model, on V5's face only.)
- **V1:** the impact statement's elements 2 and 3 (how many against normal; when the harm started). Only the arrival time is on the face.
- **V2a:** drill-down's reading at each level (no `Measure` or `MeasureObservation` on V2a's face); the case view's case and its events.
- **V2b:** the case view's events for a case (`CaseEvent`); only `Case.last_state` is on the face.
- **V4:** the harm window's start, the line a change timeline is read against (`ImpactStatement.window_start` or `Alert.start_time`, both on V3's face, not V4's).
- **V5:** Kepner-Tregoe's IS NOT side: what is not affected (`ImpactStatement.not_affected`), when it began (`ImpactStatement.window_start`), and where it is not (no model attribute). Also its distinctions and changes (changes are V4's).
- **V6:** urgency, the matrix's second axis. **No model attribute holds it**; V3's "will they clear by themselves?" holds the method's urgency judgement as text. That is a model gap as well as a face gap.
- **V7:** the standard's elements 5 to 8: what is not affected, consequence per category, how each figure is known, next update. Also element 2's baseline.

Rendering rules the layout brought in: an id is not a row of its own when the row's heading already names the thing (an id with nothing named and a gap shows "none named" on the heading); fields of one thing with no value and the same gap share one line; each view card lists its sections at the top, so the reader sees the structure and can jump to the finding.

## What the checker checks

`check_views.py` rebuilds the five files in memory and fails if any differs from the disk. It then checks:

- every step has its views, and V0 serves every step;
- every attribute a step uses, and every attribute a walk names for it, is reachable from a view of that step;
- every attribute a step records is stored and on the face of one of its views;
- every phrase a view shows is fed or has a reason;
- every way in opens on views that serve step 0.

It reports without failing the attributes (links aside) a step uses that are on the face of none of its views for any walked way in: 18 today, such as `CaseEvent.time` and `Party.contact_ref`. These are used by the model but named by no walk at that step. Each one is either a face the walks missed or a `used_by_steps` entry that is wider than the steps need. Deciding which is for the next walk.

## Open questions

1. **One page or nine?** Should the views be panels of one incident page, the industry's shape, or separate screens? This is a fit question for whoever supervises incidents. Working assumption: one page, V0 always shown, the other panels opened as the way in and the step lead. On the phone page (`views-page.html`) the same fields repeat across cards, for example `Incident.way_in` on V0 and V1, and `Component.id`, `service_name`, `environment` and `serves_flows` on V1 and V2a at walk 01 step 0; left as is until this is settled.
2. **Who is the user of each view?** Every view assumes one responder. `Role` (responder, incident commander, communicator, owner) has no eShop data. V6 and V7 may belong to the commander and the communicator.
3. **Step 2 split across V3 and V4.** Is that right, or should "recovered by itself" move to step 3, where the cases are read anyway?
4. **Part 3 (`P3` in the walks).** It has no step yet, so it has no view. The walks show that the register already holds remedies that a recovery view would need.
5. **The untested ways in.** Technical staff notice and a suspected change have no walk, so their faces are not derived and their arrival has no subtype.

## The phone page

`views-page.html` is built by `build_views_page.py`. It shows the method's question for each step and leaves out the walks' extra competency questions ("Also Q-C2 (how many should have arrived?)" and the like), to keep the step card plain. Every register code on the page is shown with its kind and its name from the eShop register; the builder refuses to write the page if a code is left bare, or if a walk's page would show a value from another walk's row.

## Later: for the tabletop to decide

Stage 5 is done when the views can run a facilitated tabletop, not when a reader alone can use them (a settled decision: the bar is the next test, not production). The fix pass applied the six High findings of an independent novice-reader review, drawings D1 and D2, the "Words used here" panel and a shorter "Next" line for triage step 0. These wait for the tabletop, one line each:

- expand a code in full on its first mention per card, then show the code and a short name.
- drop link and parent-id rows (for example "Flow:" under a stage) when the parent is already on the card; indent the child instead.
- relabel join-table headings ("Move's component", "Measure reading", "Harmed case", "Incident entry", "Operation's step").
- drop a section heading that repeats the view's name, and one of two near-identical questions.
- one "Next" sentence per way in (`next_here`), shown once in the step card; only triage step 0's line was shortened.
- replace "You're here when" with D1 (D1 is now on the step card; the per-view list is still there).
- order V2a by the way in's direction (up from the component, down from the flow).
- group the triage-step select by method part (D1 now shows the grouping; the select is still flat).
- rename "What the responder sees" to "The walk's answer".
- show units and "against normal" beside every number on V3, V4 and V2b.
- show the window start on V4, and a finding of absence as section text.
- render one of two fields that mean the same thing (`Incident.way_in`, `Arrival.kind`); flag "not known" beside a linked field that has a value.
- plainer section names ("What the descent finds" and others).
- merge the two tags for one fact in review-notes mode.
- clamp "Show all" at a list boundary, not mid-name.
- one line for two fields with the same value.
- Done in part: code and fold labels now render at 12 px or more.
- Drawing D3: the static "how the pieces fit" sketch in the key.
- D1 and D2 need a figure-decoding pass by a reader who did not draw them.
- V5: the per-failure-mode block shows test, "if the cause" and "if not"; the result (ruled in, out, open) is still free text in `Incident.notes`, not one field per mode.

## Open vocabulary questions

- **Part or component.** The glossary's "Flow model" row names the flow model's thing "component"; the method's own text (`parts.csv`, `draft-part2.csv`, the view files, the walk files) says "part" ("the part, its dependencies or its traffic"), and `conceptual-model.csv` defines a Component as "a part that does some of a flow's work". The page now labels the thing "Component" and calls the method's parts "method part N"; the method's prose still says "part". Which word the method uses is open.
- **Words added to the glossary.** The views label things the glossary had no row for (flow, stage, flow step, move, state, component, hop, measure, failure mode, expectation, arrival, party, item, configuration item, triage step, method part, standing check). The fix pass added them to `GLOSSARY.md` as drafts, each taking the definition `conceptual-model.csv` already gives; they are drafts until confirmed.
- **"Step N" in the walk files.** The walks write "step N" for both senses. The builder reads a bare number as a flow step unless the text cites the method (`TRIAGE_BEFORE` in `build_views_page.py`); the walk files should say which.
- **The method parts' names.** D1 names them from the incident's three milestones ("Is it harm, and how much?", "Where is the fault?", "Stop the harm"). Method part 3 is stopping the harm, not "recovery": repairing affected cases follows the incident as separate business work (THINKING.md, section 3).
