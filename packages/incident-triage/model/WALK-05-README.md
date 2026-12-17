# Walk 05: a dependency gives notice

**Level:** building the method's data model; eShop is the instance. **Readiness:** derived on a register instance with an invented condition, not walked. Reviewed independently; findings applied.

**Current model:** `STAGE-3-CLOSE.md` holds the current totals, which supersede the ones below. Names this walk used that the stage 3 close replaced (for example `Report.reported_by`, now `Arrival.party_id`) are mapped old to new in `triage-superseded.csv`. The review of the close re-statused `Incident.way_in` to missing in every walk's mapping, so a walk with that attribute has one more missing and one fewer maintained elsewhere than its tally below says.

## Scenario

At 13:40 (inv) a partner receiving eShop's order posts sends "degraded service from 13:00" (inv). S18, Webhook subscriber endpoint, is the register's only `external dependency`; L12 and L14 need it (lifecycle.needs). S18 is not one partner: it is "any URL a subscriber registered" (subjects.csv), and every subscription of a type receives every order (L12 if_not). The notifying partner's subscription is one of them (inv). Harm is not evident.

**Main path.** 35 orders passed L12 or L14 since 13:00 (inv). M119 and M120 show no failed handler. M79 counts HTTP attempts by status, retries included, across all subscribers: 7 server errors and no client errors (4xx) (inv). A 4xx is a refused post too, so none was seen. The harm falls on a post (one order to one subscription), and nothing records posts. So harm is **undetermined**: at most 7 refused attempts across all subscribers, which may be as few as 2 posts, none tied to an order or a subscription, and treated as harm. The model names no contact at the partner, so no one answers. **If it lists ids (inv):** 3 orders impacted, on its word, for its subscription only.

## Verdicts (`walk-05-dependency-notice.csv`)

Of 20 steps: **0 hold, 17 partly, 3 break** (7, S, 2.3). Part 3 is missing.

## The shared model

- **Added:**
  - `DependencyNotice` (7 attributes), with `sender_reference`: the sender's own incident reference, which its updates quote. `NoticeComponent` (2) holds the parts a notice is matched to, so a notice can name several.
  - `Subscription` (4): maintained elsewhere, in the webhooks database. `is_third_party` is held per subscription, as set-aside.csv says a subscriber can be ours.
  - `SubscriptionPost` (4), keyed (case_key; subscription_id): the grain the harm falls on. A subscription takes one kind of event, so a case's event is posted to it at most once. A refused or unsent post implies the case is impacted.
  - `ComponentCall` (2): the Component calls Component association, now an entity so a hop can reference it.
  - 4 relationships. `Hop makes ComponentCall` maps to subjects R22, a structured row: "exists".
- **Changed:**
  - `Hop.target` holds only a queue or topic. A call hop names its call (`Hop.caller_id`, `callee_id`), and failure modes at a call are matched to hops by that id. FM141 to FM145 match hop 3 of L12 and L14 through R22. `Hop.target_component_id` and `Hop reaches Component` are gone: they held the call's callee twice, and "matched in prose" or "derived" was wrong for a fact R22 holds in fields.
  - `ComponentFlow.edge_position` is split. `position` (before, within, after) is stored. `run_by` (us, a third party, or both) is derived from `is_third_party`. `ImpactStatement.fault_locus` derives from the two.
  - `Component.is_third_party` is blank for a part whose runner is held per subscription. Walk 05 no longer uses it.
  - `DependencyNotice.component_id` is gone, replaced by `NoticeComponent`. `sent_by` is used by 2.A and P3 as well.
  - **"derived" is now used only where every input is held.** Otherwise the row is `missing (derivable once X is held)`. For walk 05 this covers `Component.serves_flows` (needs `Move.step_id`), `ComponentFlow.run_by`, `fault_locus` and `breadth_and_trend`. Walks 01 to 04 had used "derived" the same way, and their rows are fixed too: `fault_locus` (01 to 04, needs ComponentFlow and Location), `breadth_and_trend` (01 to 04, needs Location), `missing_volume` (01, needs `Stage.expected_arrivals`), and `OutcomeComparison.expected` and `right` (04, need `OutcomeTerm.expected_from` and `actual`).
- **Reused:** 112 attributes and 37 relationships.
- **Totals:** 51 entities and 239 attributes (229 stored, 10 derived). 74 relationships: missing 33, exists 22, elsewhere 15, blank 3, ambiguous 1. 678 mapping rows. Walk 05's 133: missing 53, exists 35, elsewhere 30, blank 9, proposed 5, derived 1; 33 without an eShop value.
- `check_model.py` passes. That is verification, not validation.

## Effect on walks 01 to 04

Their verdicts stand. No step that uses a changed row holds, so turning "derived" into missing cannot lower a verdict, and no break or partly verdict rested on these rows. These rows changed:
- `ComponentFlow.edge_position` became `position` and `run_by` in each walk's step 2.2.
- The "derived" rows listed above are now missing.
- The `Hop.target` values for walks 01 to 03 now name only queues: walk 02's queues Catalog and Ordering, and none for walks 01 and 03.
- The `through` text of Component calls Component (now `ComponentCall`) and of FailureMode strikes at Hop changed. FM29 is still matched by its queues.

## Findings

1. **From a named dependency, the model reaches every move, step, stage, flow and hop.** S18 leads to L12 and L14, steps 10 and 12, ST3 and ST4, F1, and hop 3 of each, the call R22. The hop is reached through a structured register row. Only the move-to-step link is held as text (steps.source), so `serves_flows` is derivable but not derived here.
2. **The harm falls on a post, and nothing records posts.** M79 counts attempts across all subscribers, with retries. It cannot say whose posts were refused or for which orders. The notifying partner may not be among the 7. `Case.last_state` does not help either: L12 and L14 return the order to the state it left.
3. **S18's 8 failure modes are filed "not possible", each describing the harm of steps 10 and 12:** the register defect again. They also say M119 and M120 count subscribers not told. Those measures' counted_how says a refused post is not seen. The claim holds only where the handler throws. Noted at 2.7 and added to the register defect.
4. **Method candidate: the three places merge two questions.** 2.2 asks inside, upstream or downstream. S18 is within F1's span and run by a third party, which none of the three names. The method half-covers this: draft-part2 2.2 and 2.6 already say a fault outside goes to "the interface or the third party". 2.4's applies_when stops the search "once it is placed upstream or downstream", which does not say what to do for a third party within the span. The fault locus in `IMPACT-STATEMENT-FORM.md` defines inside as "a part we run" and upstream as "before our first step", so its "inside" still merges where a part sits with who runs it. Ways in B's example "an upstream outage" assumes a dependency is upstream. The model now holds the two separately (`position`, `run_by`); the method's three words should follow. Method files are not edited here.
5. The party harmed may be the one giving notice.

## Recommended, not restructured: Arrival

**Recommended for after stage 3.** `Alert`, `HealthQuestion`, `Report`, `BusinessCheck` (not `CheckFinding`, its line) and `DependencyNotice` are each a way an incident arrives. The recommendation is an `Arrival` (id, kind, incident_id) supertype.
- **Disjoint:** each arrival is one kind. A report and an alert on one incident are two arrivals, many to one to the incident, not an overlap.
- **Partial:** technical staff noticing and a suspected change (ways in A and B) have no entity yet.
- `Incident.way_in` would then be derived from the incident's first arrival.

Two limits:
- **Alert has no sender and no received time,** so the subtypes do not all repeat them.
- **Party candidate:** `DependencyNotice.sent_by`, `Report.reported_by`, `BusinessCheck.run_by` and `HealthQuestion.asked_by` are text with no contact. That is why 2.S stalls: the search points to a party the model cannot reach.
