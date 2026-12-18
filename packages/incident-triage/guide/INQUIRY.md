# What only the environment you work in can answer

**This is your own checklist, answered by reading; it is not a list to put to the person directing the work.** Each item is marked **Answer by reading** (records, documents, configuration, the environment's own rules, published sources) or **Person's call** (fit, scope, cost, what an agent may decide or do). Only a Person's call goes to the person, one at a time, when the next step needs it, with your recommendation. One kind of reading also goes to them, each time it decides something, for that situation: your reading of the organisation's own terms (T1.3, T1.4) and of the purpose's outcomes (T1.13), stated with its source for them to confirm or correct (SETUP.md, rule 12); T1.10 goes to them only where the environment's rules are silent. Tiers: **T1** early in the first session, answered by reading wherever reading can answer them; **T2** for the first real replays and the full supply map; **T3** as opportunity allows. Each question says why it matters and what changes with the answer. Record each answer with its source and a tag from SETUP.md. "Not held anywhere" is a valid answer.

## T1: early, by reading

Each T1 question is marked **Blocks step 3** (choosing the incident to replay, CONTINUATION.md step 3) or **Informs** the later step that uses it. Three block: which severity levels count as low (T1.3, the levels only), and T1.9 and T1.10, each for the candidate incident only. Nothing else waits: an unanswered T1 question is marked with the pointer still needed and is answered when its step is reached. In these marks, "step" means a step of CONTINUATION.md; a step of the method is called a triage step.

*Answer by reading.* **T1.1 Which system holds each kind of field in the supply map, and by what key?**
For design, reference, runtime, recorded and computed fields (`model/supply-map.csv`, column `kind`), name the system of record and the key a triage step would join on.
*Why:* the supply map names kinds of system, not systems. *Changes:* every `system_of_record` and `key_needed` cell; which views can be filled at all.
**Informs** step 4 (mapping the supply map), field by field as the chosen incident needs them.

*Answer by reading.* **T1.2 Is a case identity carried from the first event?**
For one critical flow, does any identifier present at the first request (a request or correlation id) get linked to the business id (an application number, an order number) once that exists, and is it on telemetry and logs?
*Why:* most runtime fields depend on that key (THINKING.md section 9). *Changes:* whether steps 3 to 5 (which cases, how many) can be answered by query or only by hand.
**Informs** steps 4 and 5. An identifier that joins records to an application is not this key; record both (CONTINUATION.md, "Expected at the destination, not blockers").

*Answer by reading;* propose a reading and let the person correct it. **T1.3 Does a severity or priority scheme exist, with a major-incident threshold, and where is it written? What does each level mean there, and which levels count as low severity?**
*Why:* steps 7 and S fell back on every walk because no scheme is modelled (THINKING.md, D15). The method proposes priority and declaration against this scheme; the incident process decides (D19). *Changes:* the Priority and Severity fields; V6; whether step S's proposal can be made from the record.
**Blocks step 3** as to which levels count as low severity: the reading is stated to the person directing the work and corrected before an incident is proposed. **Informs** step 5, at triage steps 7 and S.

*Answer by reading;* propose a reading and let the person correct it. **T1.4 Does configuration-item criticality reflect line-of-business importance?**
Read what the criticality rating measures and who sets it, then compare the criticality recorded for the parts of one critical flow with how the business ranks that flow.
*Why:* if criticality is set by technical tiering, priority derived from it can under-rate business harm, which is the gap this method aims at. *Changes:* the open question whether a part's criticality should feed priority; how step 7 is worded.
**Informs** step 5, at triage step 7. Expect criticality to reflect enterprise risk; do not feed it to priority unchecked. Each time the rating would shape a priority proposal, state your reading of what it measures for that incident to the person directing the work, for them to confirm or correct. During the replay, proposing a priority is the method's output, not a question: propose it from the harm found, record the configuration rating as one input, report what the rating measures, and set the proposal beside what the incident process decided. When the rating calls a core line-of-business application low criticality, say so in one line: "the rating measures enterprise risk, not this business's importance; priority is proposed from the harm found."

*Answer by reading.* **T1.5 Does an AI triage or incident-assistant surface already exist? If so, what does it derive impact from?**
Read first: the environment's tool catalogue, incident records and the surface's own documentation; ask for a pointer only if none of these can be reached. Does it read incident priority and configuration-item fields, a service map, a business-flow model, or case counts? Note where it sits in THINKING.md section 4's reach table.
*Why:* context, should the person directing the work later ask how the method relates to it. *Changes:* nothing in the first rounds.
**Context only.** Note what it is and what it reads; comparing or positioning the method against it is not a line of work unless the person directing the work asks for it.

*Answer by reading.* **T1.6 Are business flows mapped anywhere (stages, steps, the parts that carry them)?**
*Why:* placement (step 0) needs a flow map. Without one, the business context is worked out from the incident's evidence and the code, marked as worked out, and kept (THINKING.md, D21); an incident that touches no business flow records "no flow" and continues on the general practice (D20). *Changes:* whether the replay uses an existing map or works the context out.
**Informs** step 5, at triage step 0. Maps without recorded failure modes are expected; triage step 2.3 then answers "none known".

*Answer by reading.* **T1.7 Where do change records live, and can they be queried by part and time window?**
*Why:* 2.1 needs every change near the start time on the part and its dependencies. *Changes:* whether 2.1 can be run from records.
**Informs** step 5, at triage step 2.1.

*Answer by reading.* **T1.8 Where do known errors and problem records live, and are they linked to parts or configuration items?**
*Why:* step 2 checks "already known" first; 2.7 hands on to problem management. *Changes:* the KnownError and Problem links; whether "already known" is a lookup.
**Informs** step 5, at triage steps 2 and 2.7. No known-error records is a valid answer; "already known" then answers "no record".

*Answer by reading.* **T1.9 Are past incident records retained with their timeline, and can a low-severity incident's evidence of the time be reconstructed?**
Logs, metrics and traces have retention limits; the timeline may live in the incident record, chat or both.
*Why:* the replay needs only evidence that existed at each moment. *Changes:* which past incidents are replayable; how far back to look.
**Blocks step 3**, for the candidate incident only: its timeline and evidence of the time must still be retrievable.

*Answer by reading;* the person confirms only where the environment's rules are silent. **T1.10 What may an agent read, and what must it never do?**
Read the environment's own rules for agents and data handling, and SETUP.md's boundaries; the person directing the work confirms only where those rules are silent.
*Why:* ground rule 5. *Changes:* which replays can be run directly and which need someone else to fetch evidence.
**Blocks step 3**: what an agent may read decides which past incidents can be replayed at all.

*Answer by reading.* **T1.11 Where should the findings log, decisions log and replay records live?**
*Why:* they are the method's record from now on. *Changes:* where CONTINUATION.md step 6 writes.
**Informs** step 6. Until it is answered, keep the records in your own working folder.

*Answer by reading.* **T1.12 Is the stage kit's eShop register present?**
The stage kit is a Claude Code skill for business flow observability (from a flow's code to its map, measures, alerts and runbooks); its worked example maps eShop into a register (THINKING.md section 7). `model/build_views_page.py` and `tabletop/01-change-suspected/fill_prep.py` read that register from the environment variable `ESHOP_REGISTER` if set, otherwise from `.claude/skills/bfo-stage-kit/example-eshop` under the nearest folder above them that holds it (normally the repository root). `[recalled — verify]` that the stage kit, with that example, is installed.
*Why:* only needed to rebuild the views page; the page in the package is pre-built. *Changes:* whether you can regenerate the page after editing the views, or must set `ESHOP_REGISTER`.
**Informs** only a rebuild of the views page; the page in the package is pre-built.

*Answer by reading;* propose a reading and let the person correct it. **T1.13 What does each of the three outcomes mean operationally?**
Notice sooner, state impact sooner and correctly, stop the harm sooner: for example, impact stated within a set time, in cases and counts; a silent business failure still seen; restored sooner by how much. Read existing targets or objectives for incident response and past incident records, propose a reading of each outcome from them, and let the person directing the work correct it.
*Why:* the before-measure (T3.5) and the replay's scoring need each outcome stated as something a timeline can show. *Changes:* what the replay records per step; how the before and after are compared.
**Informs** step 5's scoring and the before measure; the replay can run before it is settled.

## T2: for the first replays and the full supply map

*Answer by reading.* **T2.1 How do relayed reports arrive?** Which channels (team chat, the incident tool, phone, a service desk queue), and does the record keep who relayed it and whom it speaks for?
*Why:* `Report.on_behalf_of` rests on an assumption that reports often arrive relayed; deferred finding 5 (channel) waits on this. *Changes:* whether channel earns a field; whether `on_behalf_of` stays.

*Answer by reading.* **T2.2 Are the harmed often staff who serve customers?** In past incidents, did reports come from staff (consultants, agents) whose customers were the ones harmed?
*Why:* step 3 now asks who is harmed downstream of the reporter. *Changes:* step 3 and step 5's wording; the impact categories.

*Person's call* (fit). **T2.3 Do the views fit a real supervisor?** Show V0, V3 and V7 for a replayed incident to the person directing the work and, if possible, one person who supervises incidents.
*Why:* fit has not been judged on a real case. *Changes:* the views' content and order; the supervisor report's design (finding 20).

*Person's call* (fit). **T2.4 What does a supervisor need to see per step to continue, question, redirect or stop?**
*Why:* finding 20 asks for evidence, how sure, what is not known and decision points as fields. *Changes:* the IncidentEntry fields; the supervisor report.

*Answer by reading.* **T2.5 Is there an existing impact statement template or communication standard for incidents?**
Compare it element by element with `IMPACT-STATEMENT-FORM.md`, then test the form on one closed incident the person directing the work names.
*Why:* the form is `[drafted]` as a standard and has not been tested on any real incident or confirmed with an incident management team. *Changes:* the form's elements and wording; V7.

*Answer by reading.* **T2.6 Where do normal levels come from?** Are there objectives, baselines or expected volumes per flow or step, and who agreed them?
*Why:* "harm" and "missing volume" need a normal; deferred finding 8 asks who owns a bound. *Changes:* Baseline and Expectation fields; step 1.

*Answer by reading.* **T2.7 Who owns each part and who is on call, and is that held by key?**
*Why:* 2.S stalled on every walk at "who can fix it". *Changes:* logical changes 2 and 3 (owner and on-call as party keys).

*Answer by reading.* **T2.8 Are business-check outputs (reconciliations, exception queues, mismatch reports) visible to triage?**
*Why:* one way in depends on them. *Changes:* the BusinessCheck arrival's source.

*Answer by reading.* **T2.9 Are notices from suppliers and dependencies recorded, and where?**
*Why:* the dependency-notice way in. *Changes:* the DependencyNotice arrival's source; where `Subscription.party_id` (D16) is filled from, since a subscription store may hold only the address the subscriber registered.

*Answer by reading.* **T2.10 Do monitoring alerts identify the part and operation, or only a message count?**
*Why:* walk 01 could place an alert only by eye because the alert named no function or part. *Changes:* the telemetry join (Component and Operation keys).

*Answer by reading.* **T2.11 Is a "health of a flow" question asked routinely, and where is it answered?**
*Why:* the health-question way in. *Changes:* whether HealthQuestion is a real arrival.

## T3: as opportunity allows

*Answer by reading.* **T3.1 Does the replay show the method's discipline mattering on messy data?** Missing readings, contradictory reports, a decoy change, a silent business failure.
*Why:* the only claimed value is the statement's form and the discipline not to call harm over early; untested on messy data. *Changes:* what the method claims.

*Answer by reading.* **T3.2 Is there a published account of the whole trace** (an incident method traced through a business-flow model down to telemetry and up to an impact statement), and does the method fit the general form of service impact analysis and model-based diagnosis (THINKING.md, D2)?
*Why:* no search has been run; borrow if it exists, and check D2's mapping. *Changes:* sources for the method; D2's status.

*Answer by reading.* **T3.3 Verify the recalled forms** in `model/view-forms.csv` against their sources (SRE book chapter 14 and appendix C; ICS 201; Kepner-Tregoe; ITIL priority).
*Why:* each view's layout rests on a recalled form. *Changes:* the views' layouts, where the source differs.

*Answer by reading.* **T3.4 Do vendors' business-flow or business-transaction features already supply any of the supply map's fields?**
*Why:* a field already held needs a link, not a method. *Changes:* supply map rows.

*Answer by reading.* **T3.5 Which incidents would serve as the before measure?** The moments (reported or detected, impact stated, fault located, harm stopped, harm started where it can be dated) of past low-severity incidents.
*Why:* the purpose is shown per incident, phase by phase. *Changes:* whether the measure can start now from records alone.
