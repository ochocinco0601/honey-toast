# Walk 01: a monitor reports it, placed from a component

**Level:** building the method's data model; eShop is the instance. **Status: derived with an invented scenario, not walked** (a model counts as walked only once its competency questions are answered on a real instance).

**Current model:** `STAGE-3-CLOSE.md` holds the current totals, which supersede the ones below. Names this walk used that the stage 3 close replaced (for example `Report.reported_by`, now `Arrival.party_id`) are mapped old to new in `triage-superseded.csv`. The review of the close re-statused `Incident.way_in` to missing in every walk's mapping, so a walk with that attribute has one more missing and one fewer maintained elsewhere than its tally below says.

## Files

- `walk-01-monitor-component.csv`: 20 steps plus Part 3, each with role, data (`Entity.attribute`, `From>To`), where it lives, status and verdict.
- `triage-data-model.csv`: the logical model.
- `triage-relationships.csv`: relationships and whether eShop holds them.
- `triage-data-model-eshop.csv`: eShop's mapping, one row per attribute and scenario; walk 01's rows have `scenario` walk 01.

## Scenario

The create-order handler's exception is swallowed (FM79); Ordering API answers 200 and logs `CreateOrderCommand failed - RequestId: <id>`. The alert is M300's count of those lines, with no function or exception type. F1, step 1, move L01 ("not created"). 97 failed of 380 (inv), from 10:02 (inv).

**Finding:** the customer is not told: the WebApp empties the basket regardless (FM74). This bears on step S (`FailureMode.customer_told`, missing).

## Design rule: a case identity from the first event

Triage needs a case identity from the first event: the surrogate PK `Case.case_key`. `correlation_id` (the request id at the first event) and `id` (Order.Id, once created) are alternate keys, and `CaseEvent` joins on `case_key` alone. eShop has one, the request id in ordering.requests, but stores no link from it to the order. **The missing link is the gap, not a missing id.**

## Other modelling choices

- **Subject supertype** for `Measure.subject_id`, as `subjects.csv` has it: a part (`Component`) or the case a flow carries (S01 Order).
- `Operation` is keyed by part and operation name (set with walk 02): a route, message, timer or call (a gRPC method or a gateway route), with `http_route` only for a route. Walk 01's operation is S05 `POST /api/orders`, kind route. `OperationStep` ties it to steps. `IncidentProblem` links incidents to problems.
- **Deferred repeating groups:** `ImpactStatement.figure_basis`, `Flow.ends_at`, `Stage.expected_arrivals`; each `cardinality_note` names the entity it would need. `Move.travels_by` is resolved: `Hop` (hop_id, kind, target) holds each hop once, and `MoveHop` (move_id, sequence, hop_id) places it in every move that travels it. L01's cell has three items; the first names two calls (Basket API and Catalog API), so it is two Hop rows.

## Counts

Walk 02 shares the model files; for the totals over both walks see `WALK-02-README.md`.

- **Steps (20):** 2 hold (1, 2.5, which now cites FM79's `expected` and `seen`; it still holds), 13 partly, 5 break (0, 3, 5, 7, S). Part 3 missing. Step 1's blank bound is allowed; it costs at steps 3 and 6.
- **Used by walk 01:** 34 entities and 142 attributes. Walk 01 has 142 rows in the eShop mapping: 43 exist, 5 exist (proposed), 6 blank, 41 missing, 40 maintained elsewhere, 2 not emitted (FM79), 5 derived. **50 have no eShop value**: their `eshop_value` is exactly "-".
- **Relationships used by walk 01:** 41. 15 exist, 3 blank, 13 missing, 10 maintained elsewhere. These are register-level statuses: `FailureMode points to Remedy` exists, though FM79's remedy is blank.
- **Roles:** four named; the method defines none yet.
- **Question codes:** 11 tagged in `question` (each glossed where a walk row uses it); Q-F4, Q-F5 and Q-C8 belong to other ways in.

## Five most consequential gaps

1. **Alert to component:** `Component.service_name` and `Operation.code_function` missing; step 0 places the alert by eye.
2. **No "normal":** step 3 cannot call 97 abnormal.
3. **No link from request id to order:** `Case.case_key` and `CaseEvent.move_id` missing; step 5 breaks.
4. **No severity link or impact level:** steps 7 and S fall back.
5. **No restore:** Part 3 is missing and FM79 has no remedy.

## Readiness

Logical model drafted with keys; mapped for eShop; external view not designed; competency questions derived, not walked.

**Next:** stage 4, a rerun on eShop with a real `identifiers.csv` and real counts.
