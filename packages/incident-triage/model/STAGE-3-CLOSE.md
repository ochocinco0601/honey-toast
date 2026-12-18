# Stage 3 close: Arrival and Party in the triage data model

**What changed:** the five ways an incident can arrive now share one supertype, `Arrival`. Who an arrival came from is now a reference to a `Party`, not free text. Applies walk 05's recommendation ("Recommended, not restructured: Arrival", `WALK-05-README.md`), with an independent review's corrections (below). Level: engineering the model, not using it on a case.

**Totals:** 56 entities and 255 attributes (244 stored, 11 derived). 88 relationships: missing 45, exists 22, elsewhere 17, blank 3, ambiguous 1. 718 mapping rows. The close's 17: missing 16, elsewhere 1; 15 without an eShop value.

These totals are the current model's, so they include the model additions made with the stage 5 views (`Incident.status` and `IncidentEntry`, the incident's running record): see `VIEWS-README.md`, "Model additions", and the views check 2 mapping fixes below (one mapping row added); and tabletop 01's `Report.on_behalf_of`, one attribute and one mapping row (`../tabletop/01-change-suspected/FINDINGS.md`, "Folded", finding 4); and the conceptual model's logical changes 1 to 7, applied after the close (`CONCEPTUAL-README.md`, "Logical model changes this implies": two association entities, `ComponentParty` and `IncidentChange`, 8 attributes net, 9 relationships and 12 mapping rows; five text attributes replaced by keys to `Party`, listed in `triage-superseded.csv`). At the close itself the model had 53 entities and 237 attributes, 77 relationships and 695 mapping rows.

Before: 51 entities and 239 attributes (229 stored, 10 derived), 74 relationships, 678 mapping rows. `python -I check_model.py` checks both lines above against the files, the before line against the saved copy of the model before the close, `baseline-pre-stage3-close/`.

## Corrected after review

An independent review of this close (14 findings) found errors. What changed, and why:

- **An arrival of any kind may have no incident**. The close had said an alert always has an incident. Part 1 step 2 can close an alert as an event with no incident (ITIL's event against incident), so that constraint made a valid outcome of the method impossible to record. Dropped from `Arrival.incident_id` and from `Arrival>Incident`.
- **`Incident.opened_by` is stored, and `Incident.way_in` is derived from it**. The close derived `way_in` from the incident's earliest arrival. The earliest arrival is not always the one that opened it: an alert grouped on after a report opened the incident would have won. A tie had no answer either. `opened_by` (FK to `Arrival.arrival_id`, one per incident, with an `Incident>Arrival` relationship) records the fact step 0 records. `way_in` is the kind of that arrival. That adds 1 attribute, 1 relationship and 1 mapping row to the totals above.
- **`Incident.way_in` maps as missing, not maintained elsewhere**. A derived attribute is derived in eShop only if all its inputs are held there. Neither `opened_by` nor `Arrival.kind` is, so its five mapping rows (walks 01, 03, 04 and 05, and the close) are now missing. The strict walks' step 0 rows (walks 03, 04, 05) quote the corrected row, so their `where_it_lives` and `status` cells for `Incident.way_in` changed. Each of those walks' per-walk tallies, and walk 01's, now has one more missing and one fewer maintained elsewhere than its README says.
- **`ImpactStatement.fault_locus` has a fourth value**, "a third party's part within". The three-valued field had no value for walk 05's S18 (within the span, run by a third party). Walk 05's mapping value now names it. The impact model's own three values (`IMPACT-STATEMENT-FORM.md`) are still a follow-on.
- **One word set for where a part sits and who runs it**: upstream, within, downstream; we or a third party, as the method says. `ComponentFlow.position` and `run_by` used before, within, after and us. The `ComponentFlow.run_by` values for walks 01 and 02 changed from "us" to "we" for that reason.
- **`Arrival.arrived_at` for an alert** means when it fired (was generated). The close's mapping row said monitoring holds firings. The register holds alert definitions (`alerts.csv`), not firings, so that claim is dropped.
- **`Party.kind` is a role**: customer, partner or supplier, or our own staff. It used to mix roles with types ("internal team", "person").
- **Views check 2 mapping fixes**. `Step.id` walk 01 now names steps 1 and 2, as walk 01's step 0 row does (it held step 1 only). `Item.id` walk 04 now holds items 17 and 23 only: item 8 for order 5207 is learned at step 2.5 and is already in `CaseLine.item_id` walk 04, so it no longer shows at step 0. `Communication.sent_at` gains a walk 02 row (maintained elsewhere, as walk 01's), so the running record shows its kind for walk 02 instead of "no mapping row"; its found_by gains walk 02. That adds 1 mapping row to the totals above.

- **Party keys hold no party in eShop** (conceptual model changes 3 and 5, applied after the close and reviewed). `Component.owner_party_id`, `Component.on_call_party_id` and `Expectation.party_id` replaced text attributes whose eShop rows said "exists (proposed)". The register holds only a proposed name as text, and `Party.party_id` is missing, so a key is not held: each such row is now missing, its value labelled "text only, no party record" with the proposal kept. Walk 05's S18 owner and on-call are blank, since a part standing for many subscribers' endpoints has neither, its runner being held per subscription. The walk files' status cells follow.

The pinned carry-over check in `check_model.py` names the mapping rows these corrections changed, and fails on any other change since the baseline copy.

## Arrival

`Arrival(arrival_id PK, kind, incident_id FK nullable, arrived_at, party_id FK nullable)`. `Alert`, `HealthQuestion`, `Report`, `BusinessCheck` and `DependencyNotice` each take `arrival_id` as both primary key and foreign key. `Incident.opened_by` points to the arrival that opened the incident.

- **Disjoint.** `kind` is the discriminator, so each arrival is exactly one kind. A report and an alert on one incident are two arrivals: many arrivals to one incident.
- **Partial.** The ways in "technical staff notice" and "a change is suspected" have no subtype yet. An arrival of either kind holds only the supertype's attributes.
- **`BusinessCheck` is the arrival.** `CheckFinding` is one line of the check, and it stays keyed by (check, sequence).
- **What moved up:** the attributes common to all five, plus `party_id`, which every kind but an alert has:
  - `incident_id` (all five had it).
  - The time it arrived (`asked_at`, `reported_at`, `run_at`, `received_at`).
  - Who it came from (`asked_by`, `reported_by`, `run_by`, `sent_by`). An alert has no sender.
- **Alert, stated as it is:** an alert has no sender, so `party_id` is always blank for one. Its delivery and acknowledgement are not modelled, so for an alert `arrived_at` means when it fired (was generated). That can differ from `Alert.start_time` (when its signal first crossed the rule), which stays on `Alert`.
- **`Incident.way_in` is derived:** the kind of `Incident.opened_by`, the arrival that opened the incident. A health question that opened the incident counts as "technical staff notice" (ways in D).
- `incident_id` is zero or one per arrival, for every kind. An alert closed as an event at step 2, a health question that found no harm, and an arrival not yet placed have no incident. The IncidentCase constraints that used to sit on `Report.incident_id` and `BusinessCheck.incident_id` now sit on `Arrival.incident_id`.

## Party

`Party(party_id PK, name, kind {customer, partner or supplier, our own staff}, contact_ref, maintained_where)`. `kind` is the role the party plays toward the flow. Whether it is a person or an organisation is not held, because no step needs it yet. `Arrival.party_id` replaces the four free-text "who" attributes. Its meaning text keeps each one's sense.

`contact_ref` points to where the contact is held. It is not the contact details. `maintained_where` names the record that keeps the party. It is held per party, not per kind, because one kind may be kept in several records.

**Why 2.S stalled in walks 03 and 05:** the search for an owner reached a party only as text, with no way to contact them. The model now names that gap. eShop does not fill it:

- **Customers** exist only as buyers in the ordering store (`case-attributes.csv` F1). Their sign-in identity is in the identity store, which is set aside as out of scope (`set-aside.csv`). Nobody has checked whether that store holds a usable contact.
- **A webhook subscriber** exists only as the URL it registered (`subjects.csv` S18: "no source names one").
- **Teams and on-call are proposed, not named** (`subjects.csv` S10 and the owner column).

So every Party attribute maps as **missing**.

## Competency question, against the walk 05 instance

The question: "Who gave notice on this incident, and how does 2.S reach them?" Walked through the model:

1. The incident has an arrival of kind "a supplier, partner or dependency gives notice", with its `DependencyNotice` row (13:40, inv).
2. The arrival's `party_id` leads to a Party of kind partner: the subscriber that receives the posts.
3. `Party.name` and `Party.contact_ref` are both blank. The register names no subscriber.

The question now reaches the right place, and the eShop answer is "not held", the same as walk 05's 2.S row. The model is no longer what stops the search. The register is.

A second question: "How did this incident arrive?" `Incident.opened_by` is the notice, so `way_in` is "a supplier, partner or dependency gives notice". Had an alert on the post count fired at 13:00 and been grouped on only after the notice opened the incident, it would be a later arrival, and `way_in` would still be the notice. (Corrected after review: the earlier rule, the earliest arrival, would have made it the alert.) In eShop neither `opened_by` nor `Arrival.kind` is held, so the answer is not derivable there.

## Walks keep their names

Walk files are records of the model as each walk read it, so they are not rewritten. `triage-superseded.csv` maps each old name to its new one:

- 18 attributes, for example `DependencyNotice.sent_by` → `Arrival.party_id`.
- 5 relationships: each subtype's link to Incident becomes `Arrival>Incident`.

The checker resolves walk references through this map. The walks' mapping rows moved to the new names unchanged: same where, status and value. The one exception is the corrections above: `Incident.way_in`'s status, and two values. Each walk README now points to this file and to the map.

A walk README's model totals describe the model as that walk left it. This file holds the current totals.

## Checker additions (`check_model.py`)

- **Superseded names:** an old name must be gone, and its new name must exist.
- **Arrival subtypes,** listed with their kinds in the checker (`SUBTYPES`). The entities keyed by `arrival_id` must be exactly those five. Each kind must be a way in (`ways_in.csv`). `Arrival.kind` must name each subtype, and each way in with no subtype. Each subtype must:
  - be keyed by `arrival_id` alone, as both PK and FK;
  - have its `Arrival>Subtype` relationship row;
  - repeat none of Arrival's attributes.
- **Stage 3 close tag:** `stage 3 close` is a found_by tag with its own mapping rows, checked the same way as a walk's.

Added after review:

- **No arrival must have an incident:** `Arrival.incident_id` is zero or one for every kind, and `Arrival>Incident` says "always" nowhere.
- **Derivations:** every attribute a derivation names exists, and a derived attribute maps as derived or missing, never as a value kept elsewhere.
- **Pinned carry-over** against `baseline-pre-stage3-close/` (a saved copy of the model before the close): the before line above is computed from it; every mapping row then exists now under its new name, unchanged unless the corrections section above names it; and a superseded relationship whose status changed must be named in this file.

## Judgment calls and open

- **`Arrival>Incident` is "missing", not "maintained elsewhere".** Monitoring and the incident record hold the link for alerts only, and nothing holds it for the other four kinds. Walk 01's `Incident>Alert` row said "maintained elsewhere". That fact now lives on `Arrival>Alert` and in the where text.
- **`Component.owner` and `Expectation.party` were free text at this close.** Both were party candidates, out of scope here. They are now keys to `Party` (`Component.owner_party_id`, `Expectation.party_id`), applied after the close from `CONCEPTUAL-README.md`, changes 3 and 5.
- **`Subscription` had no party reference at this close.** A `Subscription.party_id` would let 2.S go from S18's subscription to the partner; it was not in the design decided here. It was added after the close (`CONCEPTUAL-README.md`, change 4).
- A notice naming several parts, and the sender's own reference, were already met by `NoticeComponent` and `DependencyNotice.sender_reference`. Its used_by fix carries over: `Arrival.party_id` is used by 0, 2, 8, 2.2, 2.A, 2.S and P3.

## Model gap: cases waiting behind the harmed ones (Q-C9)

The competency question Q-C9, "Does this fault make other cases wait behind it?", has no home in the model. Found by the review of this close, run against walk 04's instance (walk-04:7, step 5): later orders for items 17 and 23 are confirmed against stock that is not on the shelf, and then wait in Paid for goods that cannot ship. On this instance the answer is yes.

- **What the model can carry:** who waits. `Item` to `CaseLine` to `Case` finds the orders that name items 17 and 23, and `Case.last_state` and `Case.waiting_since` show they wait. Each can be an `IncidentCase` row with harm "affected".
- **What has no home:** that they wait *because of* this fault, behind those cases. No attribute or relation joins a case to another case, or to the shared figure that holds it up. `IncidentCaseFinding.found_how` has no value for "followed from the harmed cases". `ImpactStatement.breadth_and_trend` covers other steps and flows, not other cases. Step 5's "could it spread" has no attribute. Cases not yet placed cannot be `IncidentCase` rows.
- **Two mechanisms, not one.** Walk 04's waiting is harm spreading through shared state (one stock figure), not a queue. Queueing, as at walk 02's single consumer on queue Catalog, is the other reading of "behind", and the model holds only `Hop.target` for it.
- **Smallest carriers named by the review, not added:** an `IncidentCase.held_by` (a reason, with an FK to Item or Hop), or an `ImpactStatement.spread` (yes, no or unknown, with its mechanism: a shared figure or a queue), plus a `found_how` value "followed from the harmed cases". Not added here: which carrier fits is a design choice for the next stage, and it needs walk 02's queue checked as the second instance.
