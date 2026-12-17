# Walk 03: an affected party reports it, from one case outward

**Level:** building the method's data model; eShop is the instance. **Readiness:** derived on a register instance with an invented condition, not walked. Reviewed independently; findings applied.

**Current model:** `STAGE-3-CLOSE.md` holds the current totals, which supersede the ones below. Names this walk used that the stage 3 close replaced (for example `Report.reported_by`, now `Arrival.party_id`) are mapped old to new in `triage-superseded.csv`. The review of the close re-statused `Incident.way_in` to missing in every walk's mapping, so a walk with that attribute has one more missing and one fewer maintained elsewhere than its tally below says.

## Scenario

At 16:10 (inv) a customer tells support "I paid but my order never shipped": order 4931 (inv). The condition is **FM114** (failure-modes row 95: L13, person hop, S17 Fulfilment staff, "nobody acts", stranded, RM14): no timer watches Paid orders. M14 by hand: 37 in Paid (inv).

**Main path: no one answers.** FM114's test lists the Paid orders and then asks "whoever ships the goods". S17 has no owner or responder, so the model names no one to ask. All 37 stay unexplained: 37 affected, harmed unknown. Order 4931 is harmed on its reporter's word only; on its record it is undetermined, like the other 36.

**Alternative, labelled: if someone in fulfilment answers (inv).** 9 shipped but still Paid, 6 nobody is preparing (4931 among them), 22 being prepared. That gives 15 impacted, worth 2,960, 15 buyers, and 2.4 does not apply. Walk rows 4, 5, 8, 2.3 to 2.6, 2.A and P3, and 11 mapping rows, carry this as a closing "If someone in fulfilment answers (inv)" clause.

## Verdicts (`walk-03-party-reports.csv`)

Main path, of 20 steps: **1 holds** (1), **16 partly**, **3 break** (7, S, 2.S). Part 3 missing.

- **2.4 applies:** 2.3 leaves all 37 unexplained. Verdict **partly**: the map leads level by level to L13's parts. S05, S12 and S10 read healthy (inv). The search stops at S17, a person with no measure, no operation and no one to ask: the place FM114 names, still unconfirmed. The step allows this outcome ("the level where the search stopped and why"). The register lacks `Move.step_id`.
- **2.5 partly:** FM121 is ruled out and FM114 is left open with the reason. The step allows that outcome.
- **If fulfilment answers (inv):** 1 holds, 15 partly, 3 break, 1 does not apply (2.4).

## The shared model

- **Added:** `Report` (8 attributes). `IncidentCase` (5), including `harm` (impacted, affected or not affected) and `harm_as_of`. `IncidentCaseFinding` (3), keyed (incident_id; case_key; found_how). `Case.waiting_since` (derived). `State.visible_to_customer`. 5 relationships.
- **Changed:**
  - `found_how` moved out of `IncidentCase`: a case can be reported, counted and listed.
  - `State.visible_to_customer` is deferred as a repeating group keyed (state_id; channel). Q-C6 needs to know whether the customer can see the harm, not the state.
  - Constraint: a report on incident I naming case X implies an IncidentCase row (I; X).
  - Relationship row 9 (CaseEvent to Move) is tagged walk 03 and step 2.0.
- **Reused:** 111 attributes, 42 relationships.
- **Checked by script:**
  - Every foreign key resolves to a primary or alternate key.
  - Every entity has a primary key.
  - The logical file has no physical names.
  - Mapping rows match `found_by`.
  - Every walk 03 reference resolves to a model row tagged walk 03.
- **Totals:** 40 entities; 184 attributes (177 stored, 7 derived).
  - By walk: all three walks 94; walk 01 only 38; 02 only 10; 03 only 18; 01 and 02 7; 02 and 03 14; 01 and 03 3.
  - 58 relationships: exists 21, missing 21, maintained elsewhere 12, blank 3, derived (ambiguous) 1.
- **Mapping:** 396 rows. Walk 03 has 129:
  - missing 49, exists 39, maintained elsewhere 28, blank 6, derived 5, exists (proposed) 2.
  - 31 have no eShop value ("-").
- **eShop:**
  - `Report.case_key` can be found only by business id. The correlation-id route is missing: x-requestid has no link to the order.
  - `Case.waiting_since`: eShop's `CaseEvent.state_after` holds only the current status, so the age is read from an outbox event type. L05 (Cancelled) writes no outbox row.
- **Walks 01 and 02:** they reference `Operation.operation_name`, `Measure>Subject`, `Component>Component` and `CaseEvent>Move`. Only those elements' `found_by` tags changed, plus `needed_by_steps` on `CaseEvent>Move`. No text the walks quote changed, and their verdicts stand.

## Findings

1. **One case leads to the others like it, not to how many are harmed.** The order number is the business id, so 4931 is placed by its state at once (Q-C8). The state leads to the 37 in Paid. With no ST3 time limit or objective, none can be called late. Only FM114's test separates them, and it needs a person the model cannot name. `IncidentCase.harm` can now hold each case as affected, with the time of the judgement.
2. **The customer can be told the state and how long it has waited, not when it will ship.** What the customer sees is not recorded, and nor is whether either front end shows that the order is late. FM114's "no one is told an order is waiting" speaks of staff, not the customer. The report and the answer had no store, so `Report` was added.
3. **The located part is a person with no owner, and that decides the walk.** S17 has no owner or responder, not even a proposed one. So no one answers FM114's test (2.5), and the search stops at S17 (2.4). No one can be engaged (2.A) or escalated to (2.S).
4. **"Which move failed" is read from an absence:** no event names a move. L13 is chosen because no ship command exists.
5. **Candidate:** a supertype over `Report` and `HealthQuestion`.
