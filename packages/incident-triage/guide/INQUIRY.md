# What only the environment you work in can answer

**This is the one authoritative question set.** Tiers: **T1** before building anything or replaying an incident; **T2** for the first real replays and the full supply map; **T3** as opportunity allows. Each question says why it matters and what changes with the answer. Record each answer with its source and a tag from SETUP.md. "Not held anywhere" is a valid answer.

## T1: before any build

**T1.1 Which system holds each kind of field in the supply map, and by what key?**
For design, reference, runtime, recorded and computed fields (`model/supply-map.csv`, column `kind`), name the system of record and the key a triage step would join on.
*Why:* the supply map names kinds of system, not systems. *Changes:* every `system_of_record` and `key_needed` cell; which views can be filled at all.

**T1.2 Is a case identity carried from the first event?**
For one critical flow, does any identifier present at the first request (a request or correlation id) get linked to the business id (an application number, an order number) once that exists, and is it on telemetry and logs?
*Why:* most runtime fields depend on that key (THINKING.md section 9). *Changes:* whether steps 3 to 5 (which cases, how many) can be answered by query or only by hand.

**T1.3 Does a severity or priority scheme exist, with a major-incident threshold, and where is it written?**
*Why:* steps 7 and S fell back on every walk because no scheme is modelled (THINKING.md, D15). *Changes:* the Priority and Severity fields; V6; whether step S can be decided from the record.

**T1.4 Does configuration-item criticality reflect line-of-business importance?**
Compare the criticality recorded for the parts of one critical flow with how the business ranks that flow.
*Why:* if criticality is set by technical tiering, priority derived from it can under-rate business harm, which is the gap this method aims at. *Changes:* the open question whether a part's criticality should feed priority; how step 7 is worded.

**T1.5 Does an AI triage or incident-assistant surface already exist? If so, what does it derive impact from?**
Ask, then read its documentation. Does it read incident priority and configuration-item fields, a service map, a business-flow model, or case counts? Place it in THINKING.md section 4's reach table.
*Why:* this method should add what is missing, not duplicate what exists. *Changes:* what the method offers: possibly a business-flow model and an impact statement form fed into an existing surface, rather than a separate tool.

**T1.6 Are business flows mapped anywhere (stages, steps, the parts that carry them)?**
*Why:* placement (step 0) needs a flow map; without one, step 0 can only name a part. *Changes:* whether the replay uses an existing map, a quick map made for the incident's flow, or none.

**T1.7 Where do change records live, and can they be queried by part and time window?**
*Why:* 2.1 needs every change near the start time on the part and its dependencies. *Changes:* whether 2.1 can be run from records.

**T1.8 Where do known errors and problem records live, and are they linked to parts or configuration items?**
*Why:* step 2 checks "already known" first; 2.7 hands on to problem management. *Changes:* the KnownError and Problem links; whether "already known" is a lookup.

**T1.9 Are past incident records retained with their timeline, and can a low-severity incident's evidence of the time be reconstructed?**
Logs, metrics and traces have retention limits; the timeline may live in the incident record, chat or both.
*Why:* the replay needs only evidence that existed at each moment. *Changes:* which past incidents are replayable; how far back to look.

**T1.10 What may an agent read, and what must it never do?**
*Why:* ground rule 5. *Changes:* which replays can be run directly and which need someone else to fetch evidence.

**T1.11 Where should the findings log, decisions log and replay records live?**
*Why:* they are the method's record from now on. *Changes:* where CONTINUATION.md step 6 writes.

**T1.12 Is the stage kit's eShop register present?**
The stage kit is a Claude Code skill for business flow observability (from a flow's code to its map, measures, alerts and runbooks); its worked example maps eShop into a register (THINKING.md section 7). `model/build_views_page.py` and `tabletop/01-change-suspected/fill_prep.py` read that register from the environment variable `ESHOP_REGISTER` if set, otherwise from `.claude/skills/bfo-stage-kit/example-eshop` under the nearest folder above them that holds it (normally the repository root). `[recalled — verify]` that the stage kit, with that example, is installed.
*Why:* only needed to rebuild the views page; the page in the package is pre-built. *Changes:* whether you can regenerate the page after editing the views, or must set `ESHOP_REGISTER`.

**T1.13 What does each of the three outcomes mean operationally?**
Find sooner, state impact sooner, restore sooner: for example, impact stated within a set time, in cases and counts; a silent business failure still seen; restored sooner by how much. Ask the person directing the work, and read any existing targets or objectives for incident response.
*Why:* the before-measure (T3.5) and the replay's scoring need each outcome stated as something a timeline can show. *Changes:* what the replay records per step; how the before and after are compared.

## T2: for the first replays and the full supply map

**T2.1 How do relayed reports arrive?** Which channels (team chat, the incident tool, phone, a service desk queue), and does the record keep who relayed it and whom it speaks for?
*Why:* `Report.on_behalf_of` rests on an assumption that reports often arrive relayed; deferred finding 5 (channel) waits on this. *Changes:* whether channel earns a field; whether `on_behalf_of` stays.

**T2.2 Are the harmed often staff who serve customers?** In past incidents, did reports come from staff (consultants, agents) whose customers were the ones harmed?
*Why:* step 3 now asks who is harmed downstream of the reporter. *Changes:* step 3 and step 5's wording; the impact categories.

**T2.3 Do the views fit a real supervisor?** Show V0, V3 and V7 for a replayed incident to the person directing the work and, if possible, one person who supervises incidents.
*Why:* fit has not been judged on a real case. *Changes:* the views' content and order; the supervisor report's design (finding 20).

**T2.4 What does a supervisor need to see per step to continue, question, redirect or stop?**
*Why:* finding 20 asks for evidence, how sure, what is not known and decision points as fields. *Changes:* the IncidentEntry fields; the supervisor report.

**T2.5 Is there an existing impact statement template or communication standard for incidents?**
Compare it element by element with `IMPACT-STATEMENT-FORM.md`, then test the form on one closed incident the person directing the work names.
*Why:* the form is `[drafted]` as a standard and has not been tested on any real incident or confirmed with an incident management team. *Changes:* the form's elements and wording; V7.

**T2.6 Where do normal levels come from?** Are there objectives, baselines or expected volumes per flow or step, and who agreed them?
*Why:* "harm" and "missing volume" need a normal; deferred finding 8 asks who owns a bound. *Changes:* Baseline and Expectation fields; step 1.

**T2.7 Who owns each part and who is on call, and is that held by key?**
*Why:* 2.S stalled on every walk at "who can fix it". *Changes:* logical changes 2 and 3 (owner and on-call as party keys).

**T2.8 Are business-check outputs (reconciliations, exception queues, mismatch reports) visible to triage?**
*Why:* one way in depends on them. *Changes:* the BusinessCheck arrival's source.

**T2.9 Are notices from suppliers and dependencies recorded, and where?**
*Why:* the dependency-notice way in. *Changes:* the DependencyNotice arrival's source; whether `Subscription.party_id` (D16) is needed sooner.

**T2.10 Do monitoring alerts identify the part and operation, or only a message count?**
*Why:* walk 01 could place an alert only by eye because the alert named no function or part. *Changes:* the telemetry join (Component and Operation keys).

**T2.11 Is a "health of a flow" question asked routinely, and where is it answered?**
*Why:* the health-question way in. *Changes:* whether HealthQuestion is a real arrival.

## T3: as opportunity allows

**T3.1 Does the replay show the method's discipline mattering on messy data?** Missing readings, contradictory reports, a decoy change, a silent business failure.
*Why:* the only claimed value is the statement's form and the discipline not to call harm over early; untested on messy data. *Changes:* what the method claims.

**T3.2 Is there a published account of the whole trace** (an incident method traced through a business-flow model down to telemetry and up to an impact statement), and does the method fit the general form of service impact analysis and model-based diagnosis (THINKING.md, D2)?
*Why:* no search has been run; borrow if it exists, and check D2's mapping. *Changes:* sources for the method; D2's status.

**T3.3 Verify the recalled forms** in `model/view-forms.csv` against their sources (SRE book chapter 14 and appendix C; ICS 201; Kepner-Tregoe; ITIL priority).
*Why:* each view's layout rests on a recalled form. *Changes:* the views' layouts, where the source differs.

**T3.4 Do vendors' business-flow or business-transaction features already supply any of the supply map's fields?**
*Why:* a field already held needs a link, not a method. *Changes:* supply map rows.

**T3.5 Which incidents would serve as the before measure?** Phase times (detect, harm stated, located, restored) for past low-severity incidents.
*Why:* the purpose is shown per incident, phase by phase. *Changes:* whether the measure can start now from records alone.
