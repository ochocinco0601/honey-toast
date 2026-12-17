# Walk 02: someone asks for the health of a flow

**Level:** building the method's data model; eShop is the instance. Walk 02 goes down from a flow. **Readiness (walked only once its competency questions are answered on a real instance):** derived on a register instance with an invented condition, not walked. Reviewed independently twice; findings applied.

**Current model:** `STAGE-3-CLOSE.md` holds the current totals, which supersede the ones below. Names this walk used that the stage 3 close replaced (for example `Report.reported_by`, now `Arrival.party_id`) are mapped old to new in `triage-superseded.csv`. The review of the close re-statused `Incident.way_in` to missing in every walk's mapping, so a walk with that attribute has one more missing and one fewer maintained elsewhere than its tally below says.

## Scenario

At 15:00 (inv) a manager asks "Is ordering OK?" of F1. No alert has fired. Queue Catalog has lost its binding for the stock-check request, so the broker drops it silently (failure-modes **FM29**, "message not routed", L04, recovery `stranded`). 211 orders (inv) sit in AwaitingValidation, the oldest since 11:40 (inv).

## Verdicts (`walk-02-flow-health.csv`)

Of 20 steps: **1 holds** (1), **16 partly**, **2 break** (7, S), **1 deferred** (2). Part 3 missing.

- **Step 2, deferred:** for way in D the no-harm checks run once harm is found, at 2.1 (changes) and 2.3 (known failure modes).
- **Steps 2.0 and 2.3, still partly:** the link from FM29 to its hop is now `derived (ambiguous)`, not `exists`. By target, FM29 could strike at hops 2 and 5 of L04 and L05 and at hops of L06 and L07, as its register row names queues Catalog, PaymentProcessor and Ordering. Only its test, which finds the Catalog binding missing, puts it at hop 2 alone. Both verdicts still follow: neither step depended on the register telling the hop.
- **Step 2.5, now partly:** FM23 and FM24 found no rows at all, which is neither their expected nor their seen result. FM29's test reads the binding, not the 211 orders.

## The shared model

- **Walk 02 added:** 2 entities (`HealthQuestion`, `State`), 9 relationships, and the stage's time limit and the measures' form, watched and how-counted.
- **Decided with this walk:**
  - `Operation` is keyed by (component_id, operation_name), with `operation_kind` (route, message, timer, or call), `http_route` (only for a route) and `code_function`. `OperationStep` and `Location` follow, in both walks.
  - `Measure.state_id` is gone. `MeasureObservation.state_id` joins that entity's key, so a measure of a whole stage is broken down by state per observation.
  - `State` is scoped to a flow: identified by (flow_id, name), with a surrogate `id` that the foreign keys use. `Move.from_state` and `to_state` are optional.
  - `Hop` replaces `Move.travels_by`. This resolves walk 01's deferred repeating group. `FailureMode` strikes at a hop.
  - `MoveComponent` (move_id, component_id, role carries or needs) holds both `carried_by` and `needs`.
  - New attributes: `FailureMode.expected` and `seen`. `HealthQuestion.finding` is split into `answer` and `reason`.
- **Also decided with this walk:**
  - `Hop` has its own key: `Hop` (hop_id, kind, target), and `MoveHop` (move_id, sequence, hop_id) places a hop in each move that travels it. The hop L04 and L05 share is one Hop row and two MoveHop rows.
  - `Hop.travels_by` is split into `kind` (call, message, outbox, poll, timer, in-process, person) and `target` (a component, queue or topic, named logically). Failure modes are matched to hops by target. `FailureMode.hop` is now derived from `Hop.kind`, so the two cannot disagree.
  - `FailureMode` to `Move` is noted as serving the needs modes only; a mode that strikes at a hop reaches its moves through `Hop` and `MoveHop`.
  - One global `State`, "none", with no flow and no stage, keys observations with no state breakdown: the part measures M300, M60 and M61. `State.flow_id` may be blank for that row only, a deliberate exception.
  - Constraint notes: a state's flow is its stage's flow, and a move's from and to states belong to the move's flow.
  - `CaseEvent.state_after` is kept as the recorded status, not derived from `Move.to_state`, because the case can be in a state the move did not intend.
  - Walk 01 step 2.5 cites `FailureMode.expected` and `seen`.
- **Checked by script:** every foreign key resolves to a primary or alternate key, every entity has a primary key, and the logical file names no register column, table, file or eShop handle.
- **Totals:** 37 entities; 166 attributes (160 stored, 6 derived), of which 101 are used by both walks, 41 by walk 01 only and 24 by walk 02 only. 53 relationships: exists 21, missing 16, maintained elsewhere 12, blank 3, derived (ambiguous) 1. 34 are used by both walks, 7 by walk 01 only and 12 by walk 02 only.
- **The eShop mapping** (`triage-data-model-eshop.csv`) now has one row per attribute and scenario (`scenario` column), so each value belongs to one walk. There are 267 rows:
  - **Walk 02, 125 rows:** exists 45, exists (proposed) 5, blank 4, missing 40, maintained elsewhere 27, derived 4.
  - **Walk 01, 142 rows:** see `WALK-01-README.md`.
  - **No eShop value:** the count is the rows whose `eshop_value` is exactly "-". It is 30 rows for walk 02 and 50 for walk 01.
- **Set-aside questions:**
  - **Q-F5,** at step 0.
  - **Q-C8,** at 2.0, partly. Order 4812 waits at the message to queue Catalog, one Hop row that L04 and L05 both travel as hop 2, so the case is placed by `hop_id` without choosing a move. The register holds no hop id, so that hop is read as one by matching the two moves' text.
  - **Q-F4** asks outward from a supplier or a changed part. It stays with ways in B.

## Findings

1. **The model can say "not OK" with no alert, but for ST2 only.** It needs a time limit per stage, counts of cases per state and the oldest case's age. eShop has these for ST2 only: a 2-minute limit proposed from the code, and measures M10, M11 and M13 (M13's alert is designed). Nothing collects them (`watched: no`), so no alert could fire, and step 3 takes them by hand. Expected arrivals are stated nowhere, and a volume drop would need them.
2. **A question needs its own record.** Without `HealthQuestion`, the incident loses how it began, and the answer to the asker has no store.
3. **Going down needs states, per flow.** Where cases sit, and the moves out, lead 2.0 and 2.4 to step 4. eShop names a state's stage only in prose.
4. **`Operation` now holds consumed messages.** Step 4's operations are message operations (S07 `OrderStatusChangedToAwaitingValidationIntegrationEvent`). The register does not hold their kind, so it is read from the form of the name. Three things do not map one to one:
   - some cells list several operations;
   - the poll's operation (S06) is blank;
   - gRPC methods and gateway routes were none of route, message or timer; they now take the kind `call`.

   A binding is still not an operation, so the location at S15 has a blank `operation_name`.
5. **One remedy per failure mode cannot hold "restore, then re-drive".** FM29 points to RM1. RM3, which restores the binding, is found only by reading. With Order.Ids, the register is ready for Part 3; the method is not.
6. **Method candidate:** parts.csv step 2 applies_when should cover way in D after harm is found.
