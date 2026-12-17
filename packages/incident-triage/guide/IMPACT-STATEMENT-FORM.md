# The incident impact statement: its form

**What this is:** the form of the impact statement the triage method writes at step 8 and that view V7 shows: its elements (slots), its three forms, its one-paragraph shape, the terms under it and the rules that govern them.

**Status:** `[drafted]` as a standard; `[reviewed]` as an impact model. Not tested on any real incident and not confirmed with any incident management team (INQUIRY.md T2.5 is the step that tests it). Known limits of the form as reviewed: it holds clearly for a shortfall at the flow's edge and for failures inside the flow; it has no failure-rate baseline (its baseline counts arrivals, not failures); it has no element for the harmed cases' value beyond the financial category line; breadth and trend (other steps and flows hit, the rate over the window) and the impact level that feeds priority are fields of the data model (`ImpactStatement.breadth_and_trend`, `ImpactStatement.level`) but not elements of the form. Element numbers below are the ones the method's step rows and the views cite ("elements 2, 5, 7").

## The terms

| Term | Definition | Kind |
|---|---|---|
| **Impact category** | One of four the flow model already carries per step: customer, financial, legal-risk-compliance, operational | design time |
| **Impact unit** | What is counted, in the affected party's terms ("orders not shipped") | design time |
| **Arrivals** | The step's own traffic in a window: the cases that arrived at it. What a baseline is compared against | design time: how counted; incident time: the count |
| **Baseline** | The expected arrivals for the same window, and the method that sets it (for example "same window, same weekday, last week"). Without it a count has no meaning: "640" says nothing until it reads "640 against about 610", which is normal | design time: the method; incident time: the value |
| **Affected** | Cases exposed to the fault in the window: they passed, or would have passed, through the failing part. Includes cases that still got their outcome | incident time |
| **Impacted** | Cases that did not get the outcome the step exists to give: failed, blocked, stranded or never arrived. Always a subset of affected | incident time |
| **Missing volume** | Baseline minus observed arrivals. Always an estimate. Reported as missing volume, never as impacted, until a fault is confirmed to cause it; until then it may be lower demand | incident time |
| **Figure basis** | Every number carries one: measured (from a named source), estimated (with its method) or not measured | incident time |
| **Cause** | What made the failure or shortfall happen, stated only once confirmed; until then "not yet known" | incident time |
| **Fault locus** | Where the failure or shortfall is observed against the flow's edge: inside (a part we run), upstream (before our first step) or downstream (after our last step). It places the problem; it does not name its cause. The data model adds a fourth value, "a third party's part within" the span; adding it here is an open follow-on | incident time |
| **Not affected** | Steps, channels or customers still getting their outcome | incident time |
| **Impact window** | Start, and end or "ongoing" | incident time |

**Design time and incident time.** The flow model can say how to count arrivals and how to set a baseline, per step. The counts themselves are made during the incident, by whatever is running then. The statement is that incident-time product; it belongs to the incident record, not to the flow model.

## The elements

Each is required unless marked. The model term is what a system would have to supply for the statement to be drafted automatically.

| # | Element | Model term | Established practice it follows `[recalled — verify]` |
|---|---|---|---|
| 1 | **What customers cannot do**, in their terms | impact unit | Status-page incident templates; external-communication guides of incident tools |
| 2 | **How many, against normal**: impacted count (or missing volume while the cause is unknown), arrivals, baseline and its method | impacted, missing volume, arrivals, baseline | Postmortem templates ("include exact numbers"); Google SRE postmortem culture. No template found names the baseline as a field; this form makes it explicit |
| 3 | **Since when**, and until when or "ongoing" | impact window | Incident-tool customer-impact start and end fields |
| 4 | **Where the problem sits** (fault locus) and, separately, the **cause** once confirmed | fault locus, cause | Affected service and region in incident tools; root-cause entities in APM tools |
| 5 | **What is not affected** | not affected | Incident update guides ("what is not affected"); Google's example postmortem ("no revenue impact") |
| 6 | **Business consequence, per category** the step carries. "None" and "not measured" are valid entries | impact category | Google SRE; postmortem templates; ITIL 4 and ISO 22301 impact types |
| 7 | **How each figure is known** | figure basis | Google SRE workbook: "a well-informed estimate is better than no data" |
| 8 | **Next update**, and what changed since the last (during the incident only) | n/a | Status pages; incident-tool update guides |
| 9 | *Optional, at resolution:* data loss, or cases needing repair | recovery | Postmortem templates |

## Its three forms

| Form | When | Carries | Reader |
|---|---|---|---|
| **Update** | During the incident, each time it changes | 1 to 8; estimates labelled; missing volume reported as "fewer than usual", never as impacted, until the cause is confirmed | incident lead, support, business owner, executives |
| **Resolution** | At close | 1 to 7 and 9, the window closed, the final counts | every audience that was told |
| **Postmortem impact section** | After | 1 to 7 and 9, exact where countable, ranges where not; the categories in full | the organisation; also the input to regulatory and materiality judgements |

## The shape, in one paragraph

> **[Impacted count, or missing volume while the cause is unknown, with its basis]** [impact unit] between **[start]** and **[end / ongoing]**, against **[baseline]** in [baseline window] ([arrivals] arrived). The problem is **[fault locus]**; the cause is **[cause / not yet known]**. **[What is not affected]** is not affected. [Category consequences, each with its basis.] Next update [time].

An invented example, in the Update form: *38 orders could not be paid between 14:05 and ongoing: 38 of the 212 that reached payment failed, against 1 failure in the same window last week (measured, from the payment step's outcome count). The problem is inside our flow, at the payment step; the cause is not yet known. Placing orders and shipping paid orders are not affected. Financial: about 3,100 in orders not taken (estimated, from the average order value). Customer: those 38 customers saw a payment error. Legal, risk and compliance: none known (not measured). Next update 15:15.* (Invented.)

## The rules

1. **Affected and impacted are never mixed, and missing volume is neither until its cause is known.** A count is one or the other by the definitions above. A reader who sees one will take it for the other unless the statement keeps them apart.
2. **Every figure carries its basis.** "None known (not measured)" is a valid entry; an unlabelled number is not.
3. **Fault locus is not cause.** A shortfall at the flow's edge places the problem; it does not explain it.
4. **Two judgments stay with a person**, made or confirmed by one, even when a system drafts the rest: the cause, and whether missing volume is impacted. A system that skips either reports "15 refunds impacted, cause the database upgrade" when neither is known.
5. **What a system needs to draft it:** per step at design time, the impact category and unit, and how arrivals are counted and the baseline set; at incident time, the arrivals for the window, the baseline value and the status of every step the flow carries (so "not affected" can be said).
