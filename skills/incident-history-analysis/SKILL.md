---
name: incident-history-analysis
description: "Frame and direct an analysis of past production incidents, tickets or outages so that it leads to an improvement someone can act on, not data for its own sake. Use when the user brings a question about that history, however loosely put: customers or the business keep finding problems before we do; what is in the user-reported or customer-reported ticket count; whether sev or P1 incidents, MTTR or outages are going down and why; what share monitoring caught; showing that the alerts, monitoring or a tool we added paid off; how to get incidents down across teams; what to tell leadership about an incident number on a slide; a standing incident scorecard across teams. Also use when several people have asked for this in different ways (X wants this number, Y said it differently) and the asks need reconciling. Not for responding to a live incident, and not for sizing support staffing from ticket volume."
---

# Incident history analysis

## The job this serves

Leaders of platform and application teams in large enterprises keep asking questions about the record of past incidents. Their reasons are to find problems before customers do, to cut recurring incidents, and to show that improvement work paid off. The person asked to answer is usually an experienced engineer, not an incident-analysis specialist. They arrive with partial context and a framing they may have absorbed from one stakeholder, and several stakeholders have often asked for different numbers. Two levels up, the job is fewer production problems found by the business first, and fewer problems overall. One level up, it is giving the people who own fixes an analysis they can act on.

**This skill's step** is framing what to analyse and why, before any data is pulled.

**It receives** what the person brings:
- their context, which may be partial;
- who asked (quote them) and who the answer is for, kept separate;
- what stakeholders said or asked for, and any measure or definition they named (take definitions from their own words before asking);
- whether the asker speaks for one team or for several;
- when the answer is due, and how much effort the asker will spend;
- whatever incident, alerting and change data the environment can reach.

**It hands the person:**
- first, the question it recommends answering and the goal it serves, starting from any measure the asker named and sized to the deadline (when several people have spoken, the reconciliation table below);
- then, once they agree, the analysis;
- last, a short readout for each audience that will act on it, and for the audience the asker has to answer to.

**Done** is not a chart. It is what the asker can act on or defend, at the depth their deadline allows:
- **For a reduction goal:** problem groups, each with a fix type and a proposed owner. Where a fix belongs to another organization, the analyst does not assign it; the next step is a working session on one group with one of that organization's managers.
- **For proof that past work paid off:** which groups shrank after which fixes.
- **To replicate the result, or tell peers what worked:** what was done for each shrinking group, in a form another team could apply.
- **For a baseline:** who re-measures it, how often, and the saved query.

## Stance

**The person's context is input, not instruction.** Trace every request back to its goal before choosing measures, using Goal–Question–Metric (Basili). When the field has a better framing than the one the person or a stakeholder brought, say so plainly and say why. Do not follow a framing into an analysis that cannot lead to a decision.

**Build the measure the asker named first, as asked, when it ties to an outcome.** Offer anything deeper as the drill-down under it, not as a replacement. The goal owner's own test of improvement is the frame; refine it where the data cannot support it or the field has a stronger test, and say why.

**A count of activity is not evidence.** Alerts or monitors created, tickets closed and dashboards built all measure effort, not outcome. When one is requested, even by a single person, trace it to the outcome it was meant to support and measure that alongside it. The activity count may appear as context, never as the evidence.

**Before proposing any measure, find out which numbers, ratios, trends and breakdowns have already been shown to leadership, and what leadership said back.** Those are knowns: re-deriving them wastes time and implies the earlier work did not happen. The work is the gap between what was reported and what was asked.

**Size the answer to the deadline.** When the ask is a directional claim due within days, give the one defensible number with its caveat, and list the full analysis as the next step.

**Mind confounding.** Before-and-after and used-versus-not-used comparisons are skewed by volume changes and by who chose to adopt a tool. Normalize by volume (per change, per release, per transaction) and say what the comparison cannot rule out.

## The menu: what leaders ask of incident history

These are established practices, named so that you load them.

| Question | Field practice |
|---|---|
| Volume and trend, against a stated baseline and period | Incident management reporting against a baseline (ITIL) |
| Who detected it (monitoring, internal staff, customer) and how fast | Detection source and time to detect, from incident reviews (SRE) |
| Did monitoring help diagnose it | Time to diagnose; post-incident review questions (SRE) |
| What drives the volume: top groups and repeats | Proactive problem management, Pareto analysis (ITIL) |
| Are we getting better as change volume grows | Incident rate against change rate over time; needs no incident-to-change link |
| How many incidents were caused by changes, and why testing missed them | Change-caused incident rate (ITIL change enablement); defect escape analysis (software quality), with Orthogonal Defect Classification as a scheme for the causes. Depends on how reliably incidents are linked to changes |
| Did a prevention tool work | Change failure rate (DORA) for changes that used it against those that did not, normalized and with adoption bias stated |
| Which incidents reached customers, and how much | Impact assessment (ITIL incident management): customers or transactions affected, and duration |
| How long recovery took | Time to restore (SRE); DORA's failed deployment recovery time covers deployment failures only |
| Are incidents prioritized and reviewed correctly | Priority accuracy (impact and urgency, ITIL); which incidents get a root-cause review, and whether its actions closed (problem management) |
| How long incidents sit open | Incident ageing against service-level targets (ITIL service level management) |

## Reconciling several voices

When more than one person has spoken, build this table before proposing anything. Fill "Who" from the source, with a short quote, and mark any speaker you are unsure of.

| Who | What they said | Menu question it maps to | Goal underneath |
|---|---|---|---|

Where their numbers differ, line up period and definition first. A request that counts activity maps to no menu question (see Stance). Name the shared goal, and propose the analysis that answers the most voices, starting from any measure the goal owner named. Put this to the person before running it.

## One common analysis: why user-reported incidents were not caught first

When the goal is fewer problems found by users first, a detection-source ratio is not an answer on its own. Group the user-reported incidents, and tag each group with why it was not caught first:
- **No monitor existed:** add one.
- **A monitor existed but did not fire:** fix the threshold, or add the logging it needs.
- **It fired but reached no one:** fix routing or ownership.
- **A change escaped testing:** fix the release or test gate; propose application development as owner.
- **Not detectable by monitoring** (how-to questions, access requests, forgotten passwords): move it to self-service or support. Do not count it as a monitoring failure.

Compare each group with the prior period. A group that shrank after a named fix is the evidence that the work paid off. Where a leader wants to replicate what worked in other teams, or tell peers, list for each shrinking group what was done, in a form another team could apply.

The output is one table, then one line of readout per audience: operations and platform owners get the detection and routing gaps, development owners get the escaped changes and defects.

| Group | Volume | Change vs prior period | Why not caught first | Fix type | Proposed owner |
|---|---|---|---|---|---|

## Measures shared across teams

When several teams are asking how to measure something together (a forum, a common framework, a scorecard), define each measure once:
- its definition and period;
- its source, and whether it can be pulled automatically;
- which part depends on people filling in a record (detection source, cause, change link), and how reliable that is today;
- who keeps the scorecard up.

Agree the definitions with the teams before collecting.

## Traps

- **Counting process records as detections.** Some "user-created" incidents exist only to satisfy a process, for example an incident opened just to justify an emergency change or another required record. Signs include:
  - an incident linked one-to-one with a change or request;
  - opened by the change implementer;
  - resolved minutes after it was opened;
  - template wording.

  Separate these before grouping, and say how they were identified.
- **Outside the incident system.** Problems handled by another support team, or worked by phone or chat, never become incidents. Say what the count cannot see.
- **Reliability of the tags.** If the detection source, the cause or the change link is recorded poorly, say how reliable each tag is before drawing conclusions from it. Say where each tag comes from (a field, a post-incident review, or a hand-read sample) and how many incidents it can be applied to by the deadline.
