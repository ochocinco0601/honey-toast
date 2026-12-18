# Supply map: how each triage field comes to exist

`[reviewed]`: drafted, then reviewed independently, with every fix applied.

## What has to be prepared before the tabletop

Before the tabletop exercise can run on eShop, 71 pieces of data have to be prepared. They fall into two kinds of
work. The hours are **estimates**, for the parts and flows the five walks used, by one person who knows the material.

**Map from eShop's code: 36 fields, about 2 to 3 days.** Design facts that eShop's code and its flow register already
imply, but that nobody has written down in a usable form.

| Work | Fields | What fills it | Estimate |
|---|---|---|---|
| Join telemetry to the parts | 3 | Read from the deployment and telemetry settings the name each part reports itself under, and from the code the kind and function name of each operation | 2 to 3 hours |
| Place each part in each flow | 5 | One entry per part per flow, saying whether the part is upstream, within or downstream; from that, who runs the part and where a fault sits follow | 2 hours |
| Tie the lifecycle to steps and stages | 7 | Turn into proper links what the register says only in prose: which step each move belongs to, an id for each state and the stage it is in, an id for each hop between parts. From these, which flows each part serves, and how widely a fault spreads, follow | half a day |
| Tie expectations and measures to steps | 3 | Name the step at which each expectation is judged and each measure counts, and which measures have a normal level | 1 to 2 hours |
| Finish what the stage kit left blank | 9 | The stage kit filled these for the early walks and left them blank for the later ones: each failure mode's test, its expected and seen values and its remedy; each move's recovery; each stage's time limit (a bound in the code); whether a remedy needs approval; each step's unit and category of impact | half a day to a day |
| Spell out what "the right outcome" means for a step | 9 | Break each step's right outcome, now a sentence, into terms: what is compared, where the expected value comes from in the case's own record, and where the actual value is recorded. For eShop's stock step the honest answer for the actual is "nothing records it", so the facilitator injects it | half a day |

**The scenario author writes: 35 fields, about 1 to 1.5 days.** Facts about the world around eShop that no code
holds, which the exercise package must state before play starts and keep consistent with what it will inject. Each
one is an exercise artificiality (see the rule below) and is logged as such.

| Work | Fields | What the package states | Estimate |
|---|---|---|---|
| Who runs and owns each part | 10 | For each part in play: owner, on-call, how critical it is, whether a third party runs it (and the subscriber endpoints, with the party holding each subscription), who performs each part made of people, and a stub configuration-item record with its key, or a statement that there is none | 1 to 2 hours |
| Records eShop has no system for | 9 | The recent changes and known errors in play, and a severity scheme with its id and its threshold for a major incident. eShop has no change system, no known-error records and no severity scheme | 2 to 3 hours |
| Normal levels and bounds | 6 | For each stage and measure in play: the expected count and its period, the objective, how normal is judged, the normal failure rate. These must agree with the readings that will be injected; the missing volume follows from them | 2 to 3 hours |
| What the customer sees | 2 | Whether the customer is told of each failure mode in play, and what the customer sees in each state | 1 hour |
| Roles | 2 | The roles the exercise uses and their duties. This is a gap in the triage method itself, not in eShop | 1 hour |
| Parties | 6 | The list of parties in play: customers, suppliers, partners and teams, with their kind and where they are kept; and which of them counts on each expectation in play | 1 hour |

**Nothing to prepare: 184 fields.** They are injected by the facilitator during play, typed by the participants,
computed from fields already filled, or already held by eShop. Two are held only because eShop's catalogue data and
its single stand-in for subscriber endpoints cover them; their notes say so.

## Words used here

- **Field**: one item of data the triage method uses, such as "the position of each component in the flow". The
  model lists 255 of them (`triage-data-model.csv`).
- **eShop**: Microsoft's public sample online shop, the only real case the effort has. It was studied from its code.
- **Register**: the written record of eShop's flows that the effort built from that code: its flows, stages, steps,
  parts, failure modes and measures.
- **Stage kit**: the effort's own tool that, given a mapped flow, proposes what to measure, what to alert on and a
  runbook for each alert. It produced much of the register.
- **Walks**: five worked cases in which one incident on eShop was taken through the method step by step, plus two
  later reviews. Each recorded, field by field, what eShop had.
- **Views**: the screens the responder works from during triage, designed on `../views-page.html`.
- **On a view's face**: shown on the screen itself, not one click away or behind a link.

## The rule, and why

**The views are the exercise's working surface.** The tabletop, the next stage, tests whether a responder can work
from what the views show. So whatever a view shows must be in place before the exercise: filled from eShop, or
written by the scenario author. A facilitator answering a question out loud does not count, because then the exercise
would test the facilitator, not the views.

That covers more than what is on a view's face. It also covers what those fields depend on: the keys of the rows they
sit in, the records their links point to, and the definitions behind them (a role can only be filled in if the roles
are defined).

Each field gets one of three answers to "what has to happen before the tabletop":

- **Map from eShop**: a design fact or link that must be filled from eShop's code. The scenario cannot stand in for
  it, because the views join through it.
- **Scenario author writes**: a fact about the world, stated in the exercise package before play and kept consistent
  with the injects. This includes stub records that eShop has no system for (configuration items, known errors,
  changes, the severity scheme). A key to such an outside record is also written this way: the package gives a stub
  record and its key.
- **None**: injected during play, typed by participants, computed from inputs already filled, or already held.

A computed field takes the hardest answer among its inputs: if any input must be mapped, so must it.

**Where this comes from (recalled, not read).** Exercise practice in the United States Homeland Security Exercise
and Evaluation Program (HSEEP) runs an exercise from a Master Scenario Events List: the injects, delivered by the
facilitator or controller during play. Background facts go to players beforehand in a situation manual. Things the
scenario simulates rather than the real system providing are recorded as exercise artificialities, so the evaluation
does not give credit for them. NIST Special Publication 800-84 (guide to test, training and exercise programmes for
IT plans) describes facilitator-led tabletops the same way. Our split follows that: runtime readings are injects;
world facts are the situation manual, logged as artificialities. The part that is ours, not from that practice, is
the ground for "map from eShop": tabletop practice would let a facilitator answer design questions out loud, and we
do not, because the views are what is under test.

## What eShop has today

Each field's eShop status is the **worst** it had in any walk, because an absence found in a later walk counts.
Worst to best: missing, not emitted, left blank; then proposed but not confirmed; held by another system; computable;
exists. The column `eshop_by_walk` lists each walk's status (w01 to w05 are the walks, s3-close and s5-views the two
later reviews, tabletop 01 the first tabletop's fold).

| Kind of fact | Exists | Computable | Held by another system | Proposed, not confirmed | Not emitted | Left blank | Missing | Total |
|---|---|---|---|---|---|---|---|---|
| Design | 52 | 0 | 1 | 2 | 0 | 11 | 27 | 93 |
| Reference | 0 | 0 | 10 | 0 | 0 | 1 | 14 | 25 |
| Runtime | 0 | 0 | 21 | 0 | 2 | 0 | 23 | 46 |
| Recorded | 0 | 0 | 15 | 0 | 0 | 0 | 61 | 76 |
| Computed | 1 | 3 | 0 | 0 | 0 | 0 | 11 | 15 |
| **Total** | 53 | 3 | 47 | 2 | 2 | 12 | 136 | 255 |

- **Kinds**: design is what the system is (its flows, stages, parts, failure modes, what each measure means);
  reference is held by the organisation's other management systems (owner, on-call, criticality); runtime is emitted
  while the system runs; recorded is written by the responder during the incident; computed is worked out from other
  fields, which the map names.
- **Left blank** means the register has a column for it and the column is empty. **Missing** means there is no place
  for it at all. **Not emitted** is one failure mode whose exception eShop never logs. **Held by another system**
  means the incident tool, monitoring, a configuration management database or the order database holds it, outside
  the register.

What stands out: most of the design exists (52 of 93). The gaps are the links between design records, everything the
responder writes during an incident (there is nowhere to write it yet), and runtime facts the code never records.

## What stalls production: 90 fields

A field stalls production when a view needs it, eShop lacks it, and no way of supplying it exists today: not mapping
by hand, not linking to a register, not reading telemetry the system already emits. By cause:

- **The views do not exist as software** (57): everything the responder writes on a view, and the keys of those
  records (the impact statement, where the fault is and the mitigation it points to, the incident's cases and the changes
  suspected, arrivals other than alerts, each step's entry in the running record). The incident tool holds free notes only.
- **The business check's output is not taken in** (11): stock counts and reconciliations exist in the business, but
  nothing brings their findings to triage.
- **The code records nothing** (14): a case key from the first event, that key on telemetry, the channel, the move
  each event belongs to, the value a step applied, each webhook post and its answer, and the exception for the failure
  mode that logs nothing.
- **No single list of parties** (5), and **computed fields whose inputs have none of the above** (3).

## Ways of supplying data the effort has none of yet

1. **Mapping the links by hand.** The stage kit produces flows, stages, steps, parts, measures, alerts and runbooks,
   but has no column, or leaves blank the column, for the 36 fields to map. Nothing yet says how to fill them or
   checks that they are filled.
2. **Linking to the organisation's registers.** Owner, on-call, criticality, configuration item, change records,
   known errors, the severity scheme and the parties all live in other systems. The stage kit proposes an owner and
   on-call from code; nothing links the parts to the real records by key.
3. **Taking in arrivals other than alerts.** Reports, notices from dependencies, questions about a flow's health and
   business-check findings have no record to land in.
4. **The views as a working record.** Designed on a page; nothing yet stores what the responder enters.
5. **Instrumenting the case.** A case key that lives from the first event to the business id, carried on telemetry
   and on every event, is the key most runtime fields depend on (column `key_needed`). No method in the effort says how
   to get it into a system.
6. **Setting normal levels and objectives.** Expected counts, normal failure rates and objectives need a figure agreed
   with the flow's owner or computed from history. For the tabletop the scenario author states them; for production
   nothing fills them yet.

## How the map was built

**Established (recalled, not read):** a source-to-target mapping, as used in data warehousing and data lineage. Each
target field gets its source system, how it is filled, and a system of record: the one system whose copy counts when
copies disagree (the Data Management Body of Knowledge, DAMA-DMBOK, chapters on data integration and metadata).

**Ours, not from that source:** the kind of fact; when it must exist (before any incident, continuously, or at the
incident); the key it depends on; and the two columns about the tabletop and production, whose ground is the exercise
practice above.

Where the map departs from the model's own labels, the row's note says so and why: a few fields the model stores are
treated here as computed, and one alert field is treated as design rather than runtime.

## Files and check

- `supply-map.csv`: the map, one row per field. Columns: field, kind, system_of_record, method, when, key_needed,
  eshop_now (worst over the walks), eshop_by_walk, before_tabletop, stalls_production, note.
- `check_supply.py`: run `python3 -I check_supply.py`. It checks that every field appears once with allowed values;
  that the eShop status is the worst over the walks; that a computed field takes the hardest answer among its inputs;
  and the tabletop rule in both directions: every field a view needs that eShop lacks has preparation work, or a note
  saying why none is needed, and nothing else does. It prints the counts above. That is verification: the file agrees
  with the model, the walks and its own rules. Whether the methods really fill the fields is for the tabletop, and
  later production, to show.
