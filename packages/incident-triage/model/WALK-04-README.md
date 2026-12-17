# Walk 04: a business check finds mismatches after the fact

**Level:** building the method's data model; eShop is the instance. **Readiness:** derived on a register instance with an invented condition, not walked. Reviewed independently; findings applied.

**Current model:** `STAGE-3-CLOSE.md` holds the current totals, which supersede the ones below. Names this walk used that the stage 3 close replaced (for example `Report.reported_by`, now `Arrival.party_id`) are mapped old to new in `triage-superseded.csv`. The review of the close re-statused `Incident.way_in` to missing in every walk's mapping, so a walk with that attribute has one more missing and one fewer maintained elsewhere than its tally below says.

## Scenario

Step 9's right outcome is "each item's AvailableStock reduced by its units" (steps.csv). A stock count to 16 Dec (inv), sent by someone the register does not name, finds items 17 and 23 over-stated by 3 units (inv). 19 orders reached Paid in the period with those items (inv), among them order 5207 (inv).

**Main path.** M32, the only per-order record, is log lines a dashboard keeps in memory (measures.csv). The week's lines are gone (inv), and no one named can confirm the count. All 19 are affected, with harm unknown.

**Why that is the main path.** The register says only that M32's lines are kept "in memory" (now `Measure.kept_for`), which promises nothing for a past week. So the main path takes the case the register cannot rule out, and the held lines are the labelled alternative, as walk 03 did with its unanswered test.

**If the lines are held (inv):** M32 lists 5207 alone, and FM139 is ruled in for it. 5207's lines account for all 3 units, so the other 18 are "not affected" by inference, which `ImpactStatement.figure_basis` records as inferred, not tested. `OutcomeComparison.actual` stays blank on both paths: a failure line says the reduction failed, not how many units were applied.

## Verdicts (`walk-04-business-check.csv`)

Of 20 steps: **0 hold, 17 partly, 3 break** (7, S, 2.3). Part 3 is missing. 2.5 is partly on both paths: with the lines held, FM139 is ruled in for 5207, but the other 18 are cleared by inference, not by the test.

## The shared model

- **Added:**
  - `BusinessCheck` (7 attributes) and `CheckFinding` (7).
  - `Item` (1): a catalogue item and its stock figure. The placeholder 'whole case' row is gone.
  - `CaseLine` (3), keyed (case_key; item_id), with `units`: a case's lines, which the step 3 join and `OutcomeTerm.expected_from` depend on.
  - `OutcomeTerm` (5). `OutcomeComparison` (7), keyed (case_key; item_id; term_id), with a foreign key to `CaseLine`; `expected` and `right` are derived. A per-line term is compared on a CaseLine. A whole-case term would be compared on (case; term); no walk has one, so nothing holds it yet.
  - `Measure.kept_for`: how long a measure's readings are kept.
  - `IncidentCaseFinding.check_id` and `check_sequence`: an optional foreign key to the `CheckFinding` that listed the case.
  - 10 relationships.
- **Changed:**
  - `found_how` gains "listed from what a business check found". A check finding naming case X implies an IncidentCase row.
  - `OutcomeTerm` rows decompose `Step.right_outcome` (stated on both).
  - Constraint: `OutcomeComparison.right` = no for a case on incident I implies `IncidentCase (I; case).harm` = impacted.
  - The eShop mapping marks FailureMode test, expected, seen and remedy "blank in eShop" for walk 04, where all 22 are blank.
- **Reused:** 112 attributes and 40 relationships.
- **`check_model.py` passes. This is verification, not validation:** it shows the files agree with each other and with its rules, not that the model answers a responder's questions. It checks keys and foreign keys (a composite one must cover a whole primary or alternate key), that relationship endpoints are entities, that associative tables named in `through` exist with their columns, physical names (now including remedy ids), the mapping, walk references, and each walk status against every relationship row of its pair. It computes the tallies quoted here and fails if this README does not quote them.
- **Totals:** 46 entities and 217 attributes (208 stored, 9 derived). 68 relationships: missing 29, exists 21, elsewhere 14, blank 3, ambiguous 1. 541 mapping rows. Walk 04's 145: missing 62, exists 33, elsewhere 31, blank 9, derived 5, proposed 5; 31 without an eShop value.
- **Effect on walks 01 to 03:** none of their rows references `CaseLine`, `Item`, `OutcomeTerm`, `OutcomeComparison`, `Measure.kept_for` or the new `IncidentCaseFinding` keys, and none of their mapping rows changed. Walk 01 quotes `Step.right_outcome`, whose meaning gained only the decomposition clause. Walk 03 uses `IncidentCaseFinding` and `found_how`, which gained a value and an optional key that walk 03 does not set. Their verdicts stand.

## Findings

1. **The model states 5207's right outcome but not what happened.** Expected comes from its lines (17 down by 2, 23 by 1, 8 by 1). Nothing records the units applied (measure-gaps step 9), so `right` is unknown for all 19, on both paths. Nor does the state help: L11 returns to Paid, so `Case.last_state`, which placed cases in walks 01 to 03, finds nothing.
2. **Finding every case with the same wrong outcome rests on one log line held in memory.** The model can ask for `right` = no; eShop answers only through M32, which the check comes too late for.
3. **The check names items, not cases.** Way in C expects "the harmed cases". Joining items to the cases' lines (`CaseLine`) gives affected cases, not harmed ones.
4. **The register marks this mechanism impossible, and that is a register defect.** All 22 modes on L11 are "not possible", judged against M14, yet FM139 describes this harm. The register keeps "not possible here" for modes the design rules out (REGISTER.md:337), and the design does not rule FM139 out. The fill steps write "not possible" for any mode no alerting measure counts (FILL-STEPS.md:882-885). Step 2.3 breaks for this reason; the walk takes FM139 from its prose as the hypothesis.

## Open, to decide later

- **Check of intent:** is `Expectation.step_id` a party's version of an `OutcomeTerm`? Left as asked, not modelled.
- **Supertype candidate, after walk 05:** `Alert`, `HealthQuestion`, `Report` and `CheckFinding` are all ways a case or an incident arrives: an "Arrival" supertype. Walk 03 named the `Report` and `HealthQuestion` pair.
