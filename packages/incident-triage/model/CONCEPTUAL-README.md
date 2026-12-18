# Conceptual model of the triage data model

**Level:** conceptual (ANSI/SPARC; `GLOSSARY.md`, "Conceptual, logical, physical and external levels"). It names what the things are and how they relate, with no keys or columns. The logical model below it is `triage-data-model.csv` and `triage-relationships.csv`.

**Status:** `[reviewed]`. Derived after the fact from the logical model, then reviewed by an independent cold reviewer; every finding is fixed here, and the two competency walks were rerun on the fixed model (below). Fit to how incidents are worked is not yet judged. Of what the logical model needed to match ("Logical model changes this implies"), changes 1 to 7 are applied; 8 to 10 are held as proposed, since no walk exercises them yet.

## The concepts, in a few lines

Something happens (an **event**), and a monitoring rule may raise an **alert** from it. A signal reaches triage as an **arrival**, by one of the ways in, sometimes from a **party**, and opens or joins an **incident**. The incident judges its **impact** on **business cases**, which move through a **business flow** that delivers a **service** and is held to **expectations**; a case's lines name **items**. The flow's work is done by **components** (parts: software, an outside endpoint, or people acting as a step), which pass work to each other by **hops**, and is counted by **measures**. Triage looks for a **fault location**, using known **failure modes**, the **mitigation** each points to, recent **changes**, and **problems**. Each part falls within a **configuration item**. Parties own parts, perform the parts made of people, and hold the subscriptions whose endpoints they run.

19 concepts, 47 conceptual relationships (44 direct, 2 path, 1 none): `conceptual-model.csv`, `conceptual-relationships.csv`. Before changes 1 to 7 were applied: 36 direct, 2 path, 9 none.

## How it was derived

1. Each of the 54 logical entities was put under the one concept it realises, using glossary terms for the concept names (see "Where each concept name is defined"). The 10 association entities (OperationStep, IncidentCase and the others) were listed on the conceptual relationship they realise, not under a concept. MoveComponent is listed on "Component carries Business flow"; its `role` column also realises "Business flow needs Component".
2. Each of the 79 logical relationships was classed. If both ends fall in one concept, it is internal to that concept. If it crosses two concepts, it must realise a conceptual relationship.
3. Conceptual relationships the field expects were added even where no logical relationship realises them. These rows have `realised` set to `none`, or to `path` with the chain of logical relationships in the `path` column.
4. `check_conceptual.py` fails (exit 1) on each of these: an entity placed other than exactly once; a reference that does not resolve; a direct reference without one end in each of its row's two concepts (so an internal relationship cannot stand for a crossing); a path that does not start at one concept, end at the other and chain through shared entities; a mismatch between `realised` and the columns filled; and **a logical relationship that crosses two concepts and is cited by no row**, directly or on a path. Current run (after changes 1 to 7): all passed; 64 of the 88 logical relationships are cited, and the other 24 were confirmed internal by the checker; 56 logical entities, 44 in concepts and 12 associations. At derivation: 55 of 79, over 54 entities. Seeded on a scratch copy, each of these made it fail: the row "Change changed Component" deleted; `Step belongs to Stage` cited on "Business flow delivers Service"; the "Incident interrupts Service" path broken; a path row with its path emptied; Item left unplaced; a misspelled reference. `check_model.py` still passes.

## Mismatches found

**A concept only partly held**
- **Event and alert.** ITIL splits events (monitoring) from incidents (harm), and the glossary rests on that split. The logical model holds the alert, which is the notification raised from an event, and its correlation; it reaches triage as an arrival of kind alert. What has no logical home is an event that raised no alert. No step of the method needs one yet, so this is recorded, not a change.

**Conceptual relationships with no logical realisation**
- **Party is held only as free text, or not at all.** Party is linked only to arrivals and record entries. The links the concept needs are text columns or absent: Expectation.party, Case.who, Component.owner and Component.on_call, IncidentRole.who; nothing for the party that performs a part made of people; and Subscription has only `is_third_party`, not the party that holds it. So "who counts on this", "whose case", "who owns or performs this part", "which subscriber runs this endpoint" and "who is working the incident" cannot be joined to the party triage must reach. (Resolved logically by changes 2 to 5.)
- **A suspected change is neither a way in nor tied to the incident.** The ways-in list includes "A change is suspected", and Change exists, but Arrival has no subtype for it and no link to Change. Nor is there a link from an incident to the changes suspected of causing it, which ITIL records on the incident. "Technical staff notice" has no subtype either. (The link from incident to change: change 7, applied; the two subtypes: change 8, held.)
- **Fault location does not reach a mitigation.** Location.mitigation_kind is text. Mitigations (Remedy) are reachable only through FailureMode, so a fault located without a known failure mode has none to point to. (Resolved logically by change 6.)
- **Incident to service is a path only:** Incident covers Case, Case is a case of Flow, Flow delivers Capability. ITIL defines an incident as an interruption to a service; the path is recorded and the checker resolves it. Whether a direct link is needed is left to a walk that asks it.
- **Measure to part is a path only:** Measure is taken on Subject, Component is a kind of Subject. Subject is a supertype over part and case; only the part is linked as one.

**Logical relationships that contradict the concept**
- **Component is held as software, but its instances include people and endpoints of many parties.** eShop S17 is "Fulfilment staff" and S18 is "any URL a subscriber registered" (register instances, labelled evidence). The concept now says a part may be software, an outside endpoint or people acting as a step; the logical Component has no kind that says which, and no link to the party that performs it. eShop's Party mapping lists fulfilment staff (S17) as a party, so one real thing was in two unlinked places. (Resolved logically by changes 1 and 2.)
- **Component.owner assumes one owner per part.** S18 stands for endpoints run by a different party per subscription. The concept now allows none, with each runner held through the subscription. (Resolved logically by changes 3 and 4.)
- **Known error is cut off from Problem.** ITIL defines a known error as a problem that has been analysed. Logically, KnownError has no link to Problem and is tied to Component.
- **Service management records sit at two grains.** Under ITIL a managed part is itself a configuration item. Here CI is held at application grain (many parts to one CI), while Change and KnownError are held at part grain. The roll-up from part to CI exists, so a problem on a CI can be followed to its parts' changes, but the records are not at one grain.
- **The logical entity for service is named Capability.** One capability is taken to be one business service here (Capability.id says "a capability (business service)"); BIZBOK and TOGAF keep the two apart.

**Entities that fit no single concept (placed, but flagged)**
- **Subject** is "a part, or the case a flow carries": a supertype over Component and Business case, placed under Measure as the thing a measure is taken on.
- **IncidentCaseFinding** joins three concepts: incident, case and the check finding that listed the case. A two-concept association cannot hold that.
- **Subscription** is placed under Hop as a subscriber's channel. But Hop.kind has no webhook kind, and no move travels by a subscription. The post to a subscriber is held as SubscriptionPost against the case, not as a hop.

## Logical model changes this implies

One line each: the change; why; the walk that shows it; and its state. Changes 1 to 7 are applied (rows in `triage-data-model.csv`, `triage-relationships.csv`, `triage-data-model-eshop.csv`, `supply-map.csv`; replaced text attributes in `triage-superseded.csv`; the eight conceptual relationships they realise are now direct in `conceptual-relationships.csv`). Changes 8 to 10 are held.

1. Add `Component.kind` (software, outside endpoint, people). Why: the concept admits all three and S17 and S18 are not software. Walk 03 (S17), walk 05 (S18). Applied. `Component.kind`.
2. Add a link from Component to the Party that performs it (an association, since a team or several persons may perform one part). Why: a part made of people is performed by a party, and "who can fix it" needs that join. Walk 03 (S17 Fulfilment staff). Applied. Association `ComponentParty`.
3. Replace the text `Component.owner` and `Component.on_call` with keys to Party, each zero or one per part, blank for a part that stands for many parties' endpoints. Why: the owner must be reachable, and S18 has no single owner. Walk 03, walk 05. Applied. `Component.owner_party_id`, `Component.on_call_party_id`.
4. Add `Subscription.party_id` -> Party, the subscriber that runs the endpoint. Why: the only route from a supplier to the flows that depend on it. Walk 05, asked from the supplier. Applied. `Subscription.party_id`.
5. Replace the text `Expectation.party`, `Case.who` and `IncidentRole.who` with keys to Party. Why: "who counts on the step", "whose case" and "who is working it" must join to the party triage reaches (README Party mismatch). Walk 03. Applied. `Expectation.party_id`, `Case.party_id`, `IncidentRole.party_id`.
6. Add `Location.remedy_id` -> Remedy (zero or one), beside or in place of `Location.mitigation_kind`. Why: a located fault with no known failure mode still needs a mitigation. Walk 03 ("what to do"). Applied. `Location.remedy_id` beside `Location.mitigation_kind`, which is kept.
7. Add an association Incident–Change (suspected, ruled in or out). Why: ITIL records the suspected change on the incident; the only link now is through an arrival of that kind. Walk 03 and walk 05 both check changes ("none recorded for S17"; "S18's are the partner's"), with nowhere to record the result. Applied. Association `IncidentChange` (`status`: suspected, ruled in, ruled out).
8. Add Arrival subtypes, or kinds with a link, for "a change is suspected" (-> Change) and "technical staff notice". Why: two ways in have no subtype (README mismatch, unchanged). No walk run yet starts from either. Held as proposed: no walk exercises it yet.
9. Add `KnownError.problem_id` -> Problem. Why: under ITIL a known error is an analysed problem (README mismatch, unchanged). Neither walk reaches it; both found no known error. Held as proposed: no walk exercises it yet.
10. Rename the logical entity Capability to BusinessService, or keep the name and state in its meaning that each row is a business service. Why: service and capability are different things in BIZBOK and ITIL. No walk shows it. Held as proposed: no walk exercises it yet.

## Where each concept name is defined

The glossary (`GLOSSARY.md`) is the rulebook for words. It has rows for Event, Alert, Way in, Incident, Impact, Priority, Service (two senses), Business case, Flow model, Problem, Known error, Change, Mitigation, Workaround and Fault localization. Each concept name below also has a glossary row; the table gives where the model defines it and what kind of term it is:

| Concept name | Defined at | Kind of term |
|---|---|---|
| Arrival | `triage-data-model.csv`, Arrival.arrival_id ("one signal reaching triage"); its kind is the glossary's Way in | ours |
| Party | `triage-data-model.csv`, Party.party_id; ITIL users, suppliers and partners [recalled] | ours |
| Component (part) | this file and `conceptual-model.csv`; ArchiMate active structure element and function allocation [recalled] | ours, on field terms |
| Hop | `triage-data-model.csv`, Hop.hop_id and Hop.kind; EIP message channel [recalled] | ours |
| Measure | `triage-data-model.csv`, Measure; OTel metric, SRE indicator [recalled] | field term |
| Failure mode | FMEA [recalled]; the runbook model [the stage kit's runbook model] | field term |
| Item | `triage-data-model.csv`, Item.id; OCEL 2.0 object type [recalled] | ours |
| Configuration item | ITIL 4 [recalled]; GLOSSARY.md 'Business application record' for the grain | field term |
| Fault location | GLOSSARY.md 'Fault localization' (SRE and operations usage [recalled]) | field term |
| Mitigation | GLOSSARY.md 'Mitigation'; the logical model calls it Remedy (runbook model, ours) | field term |

## Competency walks, rerun on the fixed model

Two walks, rerun at the conceptual level on eShop register instances by an independent review (labelled evidence; the conditions "order 4931" and "degraded service from 13:00" are invented conditions on register instances). The "Holds?" column is restated for logical changes 1 to 7, now applied: what the logical model now joins, and what the eShop instance still lacks (`triage-data-model-eshop.csv`).

**Walk 03, "Who is harmed, and who can fix it?"** (FM114: person hop at L13, S17 Fulfilment staff, 37 orders in Paid)

| Step | Conceptual route | Holds? |
|---|---|---|
| Report reaches triage | Arrival comes from Party; opens or joins Incident; names Business case | Yes, direct |
| Which cases are harmed | Incident covers Business case; Business case is judged against Expectation | Conceptually yes; the instance cannot settle harm (walk 03's own verdict) |
| Whose cases, who counts on the step | Business case belongs to Party; Expectation is held by Party | Logically yes: `Case.party_id` and `Expectation.party_id` join to Party (change 5). Instance: the case's buyer is held in the order database, not as a party; who counts on the step is proposed text only ("the customer who placed the order"), with no party record |
| Where the fault is | Incident is located at Fault location, which names Component S17 | Yes, direct |
| What to do | Failure mode FM114 points to Mitigation RM14; Fault location points to Mitigation | Logically yes by both routes: `FailureMode.remedy_id`, and `Location.remedy_id` (change 6). Instance: RM14 through FM114; nothing records a location, so none from it |
| Who can fix it | Component S17 is performed by Party (Fulfilment staff); Component is owned by Party; Incident is staffed by Party | **Logically yes, by a join**: `Location.component_id` = S17, `Component.kind` people, `ComponentParty` to `Party` (name, contact); or `Component.owner_party_id` and `on_call_party_id` to Party; `IncidentRole.party_id` for who is pulled in (changes 1, 2, 3, 5). Instance: kind people (register part_kind "person"); the performer is "Fulfilment staff", known only as S17's name, with no party record, and whether they are the shop's own staff is not recorded; owner and on-call blank; no contact held. So no one can be reached, as walk 03 found |

**Verdict:** "who can fix it" has one route, from the located part to the party that performs or owns it, and since changes 1, 2, 3 and 5 it is a join in the logical model. "Who is harmed" was already expressible and is now joined to Party too. The eShop instance still answers neither: it holds no party records, so every join to Party ends at text or nothing.

**Walk 05, "Which business flows depend on this supplier?"** (S18 webhook subscriber endpoint; a partner sends "degraded service from 13:00")

| Starting point | Conceptual route | Holds? |
|---|---|---|
| From the notice in hand | Arrival comes from Party; Arrival names Component S18; Business flow needs Component (moves L12 and L14, steps 10 and 12, stages ST3 and ST4) | Yes, direct; F1. In the register, `Move completes Step` is not held, so the step is read by hand |
| From the supplier, no notice | Party holds Hop (the partner's subscription); Hop runs between, received at Component S18; Business flow needs Component. Narrower: Business case is posted through the partner's subscription, and Business case is a case of Business flow | **Logically yes**: `Subscription.party_id` names the subscriber (change 4), so the partner's subscriptions lead to S18 and its moves. Instance: the webhooks database keeps only the URL a subscriber registered, so the partner's subscription is known only from its notice (invented) |
| "Depends on" as distinct from "carries" | Business flow needs Component is now its own relationship, apart from Component carries Business flow and Component serves Business flow | Yes; S18 is needed, not carrying |

**Verdict:** answerable conceptually from both starting points, and logically from both since change 4. In the eShop instance, answerable from a notice only: no subscription records its holder.

## What this does not settle

Whether these are the right concepts. The checker shows the two levels agree; it does not validate them. The two walks above test two questions; others, such as "which parties must we tell, and are they the ones who count on the harmed step?", have not been walked. The concepts changed on this review (Component, Arrival, Event and alert, Mitigation, Item, Configuration item, Service) have not been judged for fit.
