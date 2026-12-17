# Tabletop 01: findings during play

Logged by the facilitator as they appear. Kind: view (a screen lacked what was needed), model (the data model cannot hold it), method (a step lacks a question), package (the exercise lacks a reading).

| # | Triage step | Kind | Finding |
|---|---|---|---|
| 1 | 0 | view | Before anything is placed, the flow view (V2a) and its drawing were empty, so the responder had no map to place the incident against. Design data from the register must show regardless of placement. Fix under way. |
| 2 | 0 | model | An arrival has exactly one way in. This one is both a report from an affected party and a suspected change; the responder had to drop one. |
| 3 | 0 | view | The responder placed the stage from its own knowledge of eShop's public design, not from a view (follows from 1). |
| 4 | 0 | model | A field report often reaches triage relayed: a first-line team passes on, for example in a team chat channel, what front-line staff are hearing from customers. An arrival has one party, so the model cannot tell the relayer from the parties affected, and the reporter's words are second-hand. Needs a "reported by" and an "on behalf of" (or the affected parties), at least. |
| 5 | 0 | model | The channel an arrival came through (a team chat channel, the incident tool, a phone call) is not held; only a party's contact is. The channel says who else already saw it. |
| 6 | 0 | method | The people reporting may be internal staff serving customers (consultants, salespeople), so the harm reaches the customer through them. Step 3 should be checked for whether it asks who is harmed downstream of the person reporting. |
| 7 | 1 | view | At triage step 1, V2a showed the objective, time limit and steps covered, but not who counts on the expectation or when one case is satisfied; the responder inferred both from the objective's text. |
| 8 | 1 | model | The expectation's bound names no one who stated or owns it, so the responder cannot tell an agreed objective from a guess. |
| 9 | 1 | view | The cancellation reason recorded on the order ("The order was cancelled.") is generic; the responder placed the flow step by elimination over the map, not from the case's own record. Whether the views should show which move a case event records is open. |
| 10 | 1 | view (supervisor) | The supervisor's report is not designed; facilitator chat messages stand in for it. Working assumption for its design: it must be obvious what the supervisor is meant to read, and structured; the supervisor reads the step report only; the views are drill-down. The supervisor's moves after each step: continue, question, redirect, stop. |
| 11 | 2 | package | The responder asked for the time of the most recent cancellation after StockConfirmed; the package holds only a 10-minute window (I60). Partly answered. |
| 12 | S | package | The responder declared a major incident and paged on-call; the package holds no outcome for either action. Taken as done. |
| 13 | 0 | method | The way-in rule for "a change is suspected" (V4 finds the named change and its part, V2a from that part out) leads to the named part, not the symptom. The responder avoided it only by refusing that way in and placing the symptom first. The rule should place the symptom's steps first and treat the named change as one hypothesis. |
| 14 | 2.3 | method | Known tests were run only until one matched (FM43); the other known modes at the placed steps (FM32, FM39, FM29) were not ruled out with readings. 2.3's done_when asks for every known test run or marked not runnable; the responder stopped at the first match. |
| 15 | 8 | method / view | The impact statement missed parts of the standard's form: no legal, risk and compliance line ("none known, not measured"); no operational line (calls and chats); not that customers must rebuild their basket to re-order. V7 did not prompt for the missing categories. |
| 16 | 2.6 | view | V7 did not show who owns S08; 2.S did not escalate to the change's implementer. |
| 17 | all | test design | One run cannot separate the method's contribution from the responder model's own competence; the responder reported the views gave it the decisive test (FM43) and the change list. A second responder, or a weaker one, would separate them. |

## Triage (test: a triage step cannot answer without it AND it would change a decision in a realistic case)

| Decision | Findings | Why |
|---|---|---|
| **Act** | 13 way-in rule; 6 harm through staff; 4 relayed reports; 10 supervisor report; 15 statement categories on V7; 14 run every known test; 7 expectation on V2a; 16 owner on V7 | Each changed, or would change, placement, location, who is told, or what is said |
| **Defer** (logged; revisit if a real incident needs it) | 2 one way in per arrival; 5 arrival channel; 8 owner of a bound; 17 method vs agent | True, but no decision in this run turned on it |
| **Drop** (not our model's) | 9 eShop's generic cancellation text (a system defect; hand on as a hint); 11, 12 scenario gaps; 1, 3 already fixed | Not a gap in the method, model or views |

## Paired run

| # | Kind | Finding |
|---|---|---|
| 18 | test design | Run B (no method, no views; arrival and readings only) found the same cause, refused the catalogue rollback and sized the harm, in two rounds of readings. On clean data a capable agent does not need the method to find the cause; the method's value, if any, lies in the statement's form, affected versus not affected, visible decision points, and discipline under messy or missing data (not tested here). |
| 19 | test design | Run A2 (second with-method responder) was contaminated: the views page at triage step 0 showed run 1's step-0 readings and placement from the play log. Stopped as redundant once run B answered the pair's question. A play log must be per run, or cleared before a new run. |

## Folded

The eight findings triaged **Act**, and finding 19, folded into the method, the model and the views. Each change is the smallest that closes the finding. Checks pass: `check_model.py`, `check_views.py`, `check_supply.py`, and the page builder's own checks. Walks 01 to 05 are unchanged except where noted below.

| # | What changed | Where |
|---|---|---|
| 13 | "A change is suspected" now places the symptom first: V3 places the cases the arrival describes and V2a marks their steps; the change named is one hypothesis for 2.1 (V4), never the placement. Step 0 says so; 2.1 says a change named at arrival is tested like the rest and does not narrow the search to its part. | `model/build_views.py` WAYS, so `model/view-ways-in.csv` (moves to V3; V2a, not V4; V2a); `model/parts.csv` step 0; `model/draft-part2.csv` 2.1 |
| 6 | Step 3 asks who is harmed downstream of the person reporting when the reporters are staff serving customers (or relay what such staff hear); step 5's "who is affected" includes customers harmed through staff. | `model/parts.csv` steps 3 and 5 |
| 4 | New attribute `Report.on_behalf_of`: whom a relayed report speaks for; `Arrival.party_id` is then the relayer. No new entity. On V1 at triage step 0 (section "What came in", after who it came from) for the report way in. | `model/triage-data-model.csv`; `triage-data-model-eshop.csv` (one row, scenario `tabletop 01`, missing); `supply-map.csv` (recorded, stalls production); `check_model.py` (`tabletop 01` among the closes); `build_views.py` WAY_NEEDS; `view-layouts.csv`; totals in `STAGE-3-CLOSE.md`, `SUPPLY-MAP-README.md`, `VIEWS-README.md`; this package's `arrival-fields.csv` (the team lead relays the customers calling and chatting). Walk 03's V1 at triage step 0 gains the row, with no value. |
| 10 | A generated **Supervisor report** card on every tabletop page, above the screens: for the current triage step, then each earlier one folded (in the order the responder reached them), what it concluded, the evidence (readings cited and handed), how sure, what is not known and the decision points it raised; with the supervisor's moves (continue, question, redirect, stop). Read from the running record (`IncidentEntry.says`) and the play log only; a part the entry does not state reads "not stated". | `model/build_views_page.py` (`supervisor()`, `supCard`) |
| 15 | V7 carries, under the sentence, "Before sending: every element the standard asks for": the four consequence categories (customer, financial, legal/risk/compliance, operational), each prompting "none known (not measured)" as a valid entry, plus the baseline, the basis of each figure, not affected, where the problem sits, the owner of the part located and the next update. | `model/build_views_page.py` (`standard_check()`, `chkHtml`); applies to every walk's V7 |
| 14 | 2.3 now says: do not stop at the first match; run every remaining known test and rule each other mode in or out with a reading. | `model/draft-part2.csv` 2.3 |
| 7 | The view already listed who counts on the expectation and when one case is satisfied for every walk; this package's prep slice lacked them. Both now come from the register (e2, e3) and show on V2a at triage step 1 once the stage is placed. | `prep-slice.csv`, `fill_prep.py`, `prep-filled.csv`, `world-fact-scope.csv` |
| 16 | V7 shows the owner of the part located at triage step 8 for every way in (V6 already did at 2.S); 2.S also escalates to whoever made the change when a change is the cause or the leading hypothesis. | `model/build_views.py` (V7_OWNER, SHOWS), so `view-fields.csv`, `views.csv`, `view-shows.csv`; `model/draft-part2.csv` 2.S. Walks 04 and 05 gain the owner row on V7. |
| 19 | A play log is per run: `play-log.csv` renamed `play-log-run1.csv`; each TABLETOPS entry names its run and reads only `play-log-run<N>.csv`, so a new run starts clean; a stray `play-log.csv` fails the build. | this package; `model/build_views_page.py` (TABLETOPS, `load_tabletop`) |

| # | Kind | Finding |
|---|---|---|
| 20 | model | The supervisor report reads "none cited / not stated" for evidence, how sure, not known and decision points, because the running record holds only the answer as prose (IncidentEntry.says); the facilitator logged everything there. For an agent responder supervised by a person, each entry needs its evidence (the readings and fields it rests on), how sure, what is not known, and any decision point, as fields. Act, in the design of the supervisor report on real incidents, where fit can be judged. |
