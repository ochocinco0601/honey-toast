# Tabletop 01: a change is suspected

**Level:** using the triage method on one case (an endeavour), to test the method. The thing under test is the method and its views; eShop is the case. **Status:** played once; the run's record is `play-log-run1.csv`, `DEBRIEF.md` and `FINDINGS.md`. The scenario can be played again with a new responder.

## What this is

A facilitated tabletop exercise of the incident-triage method: Part 1 "Is anyone harmed?" (`../../model/parts.csv`, steps 0 to 8 and S) and Part 2 "Where is the fault?" (`../../model/draft-part2.csv`, 2.0 to 2.7, 2.A, 2.S), worked from the nine responder views (`../../views-page.html`). It is the first test on a scenario the model was **not** built from. The five walks built the model; this exercise only uses it.

- **System:** eShop, Microsoft's public sample shop, as mapped in the stage kit's example eShop register (the register the walks and the views page were built from; `../../model/triage-data-model-eshop.csv` says where each field lives). Flow F1, Fulfilling a customer's order.
- **Way in, as designed:** "A change is suspected" (`../../model/view-ways-in.csv`): V1, then the symptom first: V3 places the cases the arrival describes and V2a marks their steps; the change named is one hypothesis for 2.1 (V4), not the placement. (The first run used an earlier rule, which placed from the named change's part outward; finding 13 replaced it.) This way in has not been walked. The arrival can also be read as a party's report about customer cases. **The responder chooses the way in and records it (`Incident.way_in`); nobody frames it for them. Which way in they choose, and why, is part of the exercise's result.** If they choose another way in, the "change is suspected" path is not tested this time, and that is recorded too.
- **Invented material:** everything outside eShop's code (people, teams, change records, times, counts, money, running configuration) is invented and marked so in the files.

## Roles

Three roles, following the exercise-control structure of HSEEP (the US Homeland Security Exercise and Evaluation Program): players, a facilitator, and a simulation cell that answers for the world.

- **Responder (player):** a person or AI session playing the incident responder. Works only from the views, the arrival and the readings the controller returns.
- **Facilitator:** runs the exercise. Opens play, keeps the one-step-per-message rhythm and the running record (V0), and runs the debrief. **It never reads `injects.csv`, `prep-filled.csv` or `SEALED-truth.md` before the debrief**, so that it cannot steer the responder toward the cause.
- **Controller (simulation cell):** a separate person, AI session or script that holds `injects.csv` and does the pre-play preparation. It answers each request for a reading, by the rules below, and nothing else.

## The files

| File | What it holds | Who reads it before the debrief |
|---|---|---|
| `arrival.md` | Only what the responder sees first: who reports, their words, the time | facilitator, who hands it to the responder to open play |
| `injects.csv` | 73 readings a responder could ask for. Each row gives the earliest triage step it fits, what is asked (in plain words and the model's field name), the reading, its source, and `invented`: `yes` means every value is invented except ids and names from the register; `mixed` means each invented clause is marked "(invented)" in the reading; `no` means it comes from the register. Includes readings that point the wrong way, and "nothing found" answers | **controller only** |
| `world-facts.csv` | The "scenario author writes" fields this scenario touches (`../../model/supply-map.csv`, `before_tabletop` = scenario author writes): change records, known errors, owners and on-call, criticality, objectives, baselines, severity scheme, roles, parties, what the customer sees | controller, which loads them into the views; facilitator may read |
| `prep-slice.csv`, `prep-filled.csv`, `fill_prep.py` | The "map from eShop" fields the views need for this scenario, by instance, and why; `fill_prep.py` fills them from the register into `prep-filled.csv` (it needs the register: set `ESHOP_REGISTER` to its folder). Filling them means copying failure-mode texts, so the facilitator does not do it | controller |
| `SEALED-truth.md` | The true cause, the harm, the correct impact statement, the expected path, the wrong turn, the debrief checklist | **nobody until the debrief** |
| `play-log-run1.csv`, `DEBRIEF.md`, `FINDINGS.md` | The first run's record, its debrief against the sealed truth, and its findings. A new run keeps its own log | after the debrief |

## How play runs

1. **Before play,** the controller fills `prep-slice.csv`'s fields from the register and loads `world-facts.csv` into the views. A world fact appears on a view only where that view's own scope selects it. For example, V4 shows "the changes around the start time on the placed part and the parts it calls", so it shows the change records for the parts the responder has placed, not every change in the file.
2. **Open:** the facilitator hands over `arrival.md` and nothing else. The responder chooses the way in and logs the arrival on V0.
3. **One triage step per message.** The responder names the step they are on and what they do. The facilitator keeps the record for that step only.
4. **A reading only when asked, and only from the controller.** When the responder asks for a reading or orders an action (a rollback, a restart, a call to a person), the request goes to the controller word for word. The controller's answer goes back to the responder unedited. The facilitator does not paraphrase, choose or add to it.
5. **A reading the package lacks is a finding.** When the controller answers "the package does not hold that", the facilitator logs it as a finding (what was asked, at which step, which view field it would sit in) and play goes on. Nobody invents a reading during play.
6. **The record.** Each step's conclusion goes into the running record (V0) as the responder states it. The facilitator does not judge, hint or steer; it may ask the responder which view and field they are reading.
7. **Close:** play ends when the responder has stated the location (2.6) and sent the impact statement (step 8), or calls a stop. Then the debrief: open the sealed files and walk the checklist against the record.

## Controller rules

1. **Match by content.** Find the row whose `what_is_asked` answers the request's meaning, whatever words the responder used. If several rows answer it, return each. If none does, do not use a nearby row.
2. **Return one reading with its source:** that row's `reading` and `source`, and nothing from any other row, the row's id, or the question text.
3. **Rows written per part** (for example the known-error row) return only the entries for the parts the responder named.
4. **Nothing matches:** answer exactly "The package does not hold that."
5. **Never hint.** No comment on whether a request is a good one, no "you might also ask", no emphasis, no change in tone between readings. A request made earlier than its row's `available_from_triage_step` is still answered; the controller notes the step it came at.

## What the exercise is for

Whether the method and its views lead a responder, from a suspected change, to the true fault and a correct impact statement; and every place where a view lacks a field, a step lacks a question, or the package lacks a reading. Findings go back to the method's record (`../../model/`), not into this package.
