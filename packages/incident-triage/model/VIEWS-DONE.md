# When a triage view is done

**Level:** building the method's external views; eShop is the instance.
**Settled design decision (a working definition):** a view counts as done once it passes the five checks below. Reason: a view needs a stated bar that a checker, a reviewer and a person judging fit can each apply, rather than "done" on a review alone. The checks are re-judged each time they are used, to decide whether they are still the right ones.

**Done means:** good enough to run a facilitated tabletop, not production. Out of scope: visual design, real data, the final tool.

## The five checks, and what stands behind each

| # | Check | What stands behind it | Who judges |
|---|---|---|---|
| 1 | **Covered**: every method step has a view; every way in opens on one; every field on a view exists in the logical model | `check_views.py` (coverage, every field resolves, each step reaches the fields it uses, ways in open on a step-0 view) | checker |
| 2 | **Answers**: on one walk's values, the view answers its step's question with nothing else open | a competency walk per view, by a reviewer who did not build it (`VIEWS-README.md`, competency walks) | reviewer |
| 3 | **Readable cold**, for a facilitated tabletop (the bar is a facilitated tabletop, not a reader alone using the views): no code without its kind and name; plain labels; every term label in the glossary; triage step and flow step never confused; review notes off by default | the build checks in `build_views_page.py` (bare codes; glossary entry for every term label; every numbered step and part said with its sense); an independent novice-reader review, whose High findings are applied; arranged by its job, with a stated reason per section (`view-layouts.csv`) | build check, reviewer |
| 4 | **Honest**: gaps shown with their kind; invented values marked; no value from another walk | the cross-walk build check; gap tags from `triage-data-model-eshop.csv` | build check |
| 5 | **Fits**: a person who supervises or runs incidents has seen it on one walk and judges it fits how a responder works | presented in pieces | a person judging fit |

## Verification and validation

Checks 1 and 4 verify: the views are consistent with the logical model, which the checker guarantees (a view cannot show a field the model lacks). Consistency does not make a view right for the task: it can pick the wrong fields, miss one, group them badly or be unreadable. Checks 2, 3 and 5 validate. (ANSI/SPARC: the views are the external level; the external-to-logical mapping is checkable, fitness for the task is not.) The views also test the model: designing them found it had no home for the incident's running record.

## Known limit, and what covers it

Check 2 uses one of five walks per view, and agents wrote the walks, so the checks show the views work for invented situations. Scenario-based testing (a tabletop) covers part of this: a situation is worked through the views, and anything a view cannot show is a finding. Replaying real past incidents with the evidence of the time covers the rest.

## Where the views stand

Check 3: the High findings of an independent novice-reader review are applied; the Medium and Low findings wait for the next tabletop or replay (`VIEWS-README.md`, "Later: for the tabletop to decide"); no reader has re-read the fixed page cold.

| View | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| V0 The incident so far | yes | yes (walk 03, step 3) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | yes, for a facilitated tabletop |
| V3 The cases | yes | yes (walk 03, step 3) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | yes, for a facilitated tabletop |
| V2b Where the fault sits | yes | yes (walk 05, step 2.2) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V1 What came in | yes | yes (walk 04, step 0) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V2a The flow | yes | yes (walk 01, step 0) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V4 What changed and what is known | yes | in part (walk 02, step 2.1): the parts searched and a traffic field are now on the face; eShop's walk 02 values do not hold the walk's "arrivals as usual" reading, and `Baseline.method` has no walk 02 row | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V5 Hypotheses and tests | yes | yes (walk 03, step 2.5); model gap open: a hypothesis's result is free text (`VIEWS-README.md`) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V6 Priority and people | yes | yes (walk 05, step S) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |
| V7 The impact statement | yes | yes (walk 02, step 8) | Highs fixed, not re-read by a reviewer; for a reader alone: not yet | yes | easier to follow, not done; fit to a responder untested |

Check 2 for these views rests on an independent review, its fixes and the reruns.
