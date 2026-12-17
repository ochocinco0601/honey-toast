# Tabletop 01 debrief

Run by the facilitator after play, against the scenario's true cause, which was written with the scenario and kept sealed from the facilitator and the responder until the debrief (HSEEP exercise control). The scenario is invented, on eShop. Responder: a fresh agent, working only from the method, the views and readings handed over by a controller. Supervisor gates were dropped after step 2 (a supervisor's per-step judgment on an invented case tests nothing); decision points were logged instead.

## Result: the method carried the responder to the true fault and a usable impact statement

| Check | Result |
|---|---|
| True cause found | **Yes.** FM43 at S08 Payment Processor, via CHG-4473, flow step 7 (6 not completed), stage ST2. Matches the sealed truth exactly. |
| Red herring avoided | **Yes.** CHG-4471 (catalogue release) tested and ruled out; its rollback, which the reporter asked for, explicitly not taken. |
| Way in | Chose "an affected party reports it", not "a change is suspected". It placed the symptom first, which avoided the sealed truth's plausible wrong turn; but the change-suspected way in was therefore not exercised as designed (finding 13). |
| Named order read before theorising | Yes (step 0, I03 and I04). |
| StockConfirmed before Cancelled noticed | Yes; it placed the flow step by it. |
| All changes, not only the named one | Yes, at 2.1 (V4 once the payment step was placed). CHG-4473 first seen at 2.1. |
| Harm | 76 orders, 71 customers (5 re-ordered and failed again), $6,412.30, from 13:53:41, ongoing, does not clear. All match. |
| Priority and declaration | P1; major incident declared with the reasons. Match. |
| Mitigation | Rollback of CHG-4473 through approval (RM13), at 2.A. Match, though after the FM43 read rather than as soon as the change lined up. |
| Known tests at 2.3 | FM43 run and matched; FM28 and FM37 ruled out; FM32, FM39, FM29 not run (finding 14). |
| Location | S08 configuration via CHG-4473, within the span, run by us, roll back. Match; owner not shown (finding 16). |
| Impact statement | Count, window, baseline, locus, cause, not affected, financial, customer, next update: present. Missing: legal/risk line, operational line, the emptied baskets (finding 15). |
| Hand-on to problem management | Strong: the pre-approved change with no key list, the shared settings file, the undeployed alert on payment-failed cancellations, the reasonless cancellation text. Matches the sealed list and adds the shared-file blast radius. |

## What this does and does not show

- It shows the method and views can carry a capable agent from a misleading report to the true fault, the right mitigation and a mostly complete impact statement, on a scenario the model was not built from.
- It does not show how much was the method and how much the agent (finding 17). It does not test the change-suspected way in as designed (finding 13). Fit for a human supervisor can only be judged on real incidents.

## Findings

17 during play, in `FINDINGS.md`: model 4, view 6, method 4, package 2, test design 1. Three more came after: 18 and 19 from the paired run (test design), and 20 on the supervisor report (model); 20 in all. Package findings are faults in the exercise. The rest go back to the model, the views and the method.

## Paired run: with the method (run 1) against without it (run B)

Purpose, stated before the results: decide what the method can claim to add beyond a capable agent. Run A2 was stopped as redundant and contaminated (finding 19). Run B's final report is `run-B-report.md`.

| | Run 1, with method and views | Run B, no method, no views |
|---|---|---|
| Cause and location | CHG-4473, payment-processor setting, flow step 6/7 | Same |
| Catalogue rollback | Refused | Refused |
| Harm figures | 76 orders, 71 customers, $6,412.30, from 13:53:41 | Same |
| Speed | About six steps of readings | Two rounds of readings |
| Baseline in the statement | Yes (0 in 28 days; 59 of 60) | No (in its report, not its message) |
| How each figure is known | Partly ("measured from the order database and the payment log") | No |
| Not affected | Placing orders, stock checks; shipping of paid orders not checked | Not stated, beyond "the catalogue update was not involved" |
| Where the fault sits and who runs it | Within our flow, at the payment step | Not stated |
| Resolution claimed | "Ongoing until the fix is active"; step 4 to confirm orders paid again before closing the window | **"Resolved", "new orders are now completing normally"**, on one reading that the first orders after rollback are paid; end time approximate |
| Things only it saw | Shared settings file may reach other services; other keys reverted by the rollback | Customers found it 75 minutes before monitoring did |

**Reading:** on clean data the method does not find the cause better or faster; a capable agent does that alone. What the method added here is the statement's form (baseline, basis of figures, not affected, fault locus) and the discipline not to call harm over before it is confirmed. That is what the method can claim, modestly; one invented scenario with clean data is weak evidence, and the method's discipline under messy or missing data is untested.
