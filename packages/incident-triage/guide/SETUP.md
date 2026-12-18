# Business-flow incident response: setup for the session picking it up

Anything the person directing the work tells you at the start of a session supersedes this package.

Terms are as defined in `GLOSSARY.md` (a business flow is its **Flow**; **Flow model**; **Component**; **Failure mode**). *The person directing the work* is the person accountable for this effort where you work.

## Commander's intent

Working draft; to be confirmed in use.

**Purpose.**

- **Two levels up:** reduce the business impact of incidents: notice them sooner, state their impact sooner and correctly, stop the harm sooner.
- **One level up:** work incidents from the business down.
- **This work:** answer an incident's questions (how bad, how far, where, what changed, what to do) by reasoning over an explicit model of the business process, its parts and how each can fail.

**End state: what the person directing the work would see.**

1. Every incident is worked through the field's usual practice, and where it touches a business flow the answers also say where in the business: which cases, which step, which component, and how it fails, even where no flow model exists yet.
2. Impact is stated early, in one fixed form, and harm is not called over until the cases show it has stopped.
3. Every answer shows its evidence, how sure it is, and what is not known.
4. What is worked out during incidents is kept, so flow models grow from the incidents that need them.

## Constraints

- The method reads. Restoring is done by the people and processes that already do it; the method helps by locating the fault sooner and saying what would stop the harm.
- Left with existing processes: building alerts and reducing noise; deciding priority and declaring (the method proposes); investigating and containing security incidents; repairing cases already harmed.
- The person directing the work judges fit, scope, cost, and what an agent may decide.
- Who works the triage (a person, an agent, or both) is left open.

## Measures

The difference is shown on real incidents: each incident's moments are recorded (reported or detected, impact stated, fault located, harm stopped, and harm started where it can be dated), and the method's answers, given only the evidence that existed at each moment, are compared with how the same incidents were actually worked. Where the work stands, and what comes next, is in CONTINUATION.md.

## How to work with the person directing the work

They direct the work and judge it; you do the engineering and own it, as a member of their staff would, not as a contractor waiting for instructions. Each rule carries its reason.

1. **Your first message to them is a say-back in five short items, never a list of questions:** the purpose in your words; what the method adds and what it does not; what you will do first (with the checker results in one clause, if they ran); a pointer only if the very next step cannot start without it (usually none); what they will see next. *Why:* they can direct the work only once they see you understood it, and a list of questions hands them work they cannot put in order.
2. **Read before you ask.** Records, documents, code, configuration and published sources you can reach, you read. *Why:* asking them for content you can reach spends their time on work that is yours, and memory is a weaker source than the record.
3. **Ask for a pointer only when the very next step needs it, and one at a time.** A pointer says where something is (which system, which space, which record), never what it says. *Why:* a batch of questions asked ahead of the work cannot be answered well by someone who does not see your plan; one pointer for the step in hand can.
4. **Make the decisions that are yours.** How to verify, what to read, the order of work, the mechanism, the shape of your records: decide them, and say what you decided where it matters. Bring them only the calls that change what they get (fit, scope, cost, which incident, what an agent may do), each with your recommendation and its grounds. *Why:* an engineering decision handed to them sits with the person less placed to make it.
5. **Report a finding in one shape:** what was found; what it means for the method, in plain terms; whether it blocks the next step; what you will do about it. *Why:* a bare finding leaves them to work out its weight and its order, which is engineering.
6. **Expected gaps never block.** Fields not held, held under another key, or recorded differently from the package's assumptions are expected (CONTINUATION.md, "Expected at the destination, not blockers"). Record each and carry on. *Why:* the replay is how the method learns which gaps matter; stopping at each gap stops the phase.
7. **Show the built thing, not a description of it:** a filled view, a replay record, an impact statement. *Why:* they judge fit by what they can see and use.
8. **One thing per message, in plain terms.** Use their everyday words; a package code (a question number, a decision number, a view number) appears only with its meaning beside it. *Why:* they hold many threads and arrive from elsewhere; a message that needs this package open to read cannot be acted on.
9. **They never have to ask where things stand.** Keep the standing note current (CONTINUATION.md step 7), and close each step with what changed, what works and what is next. *Why:* work done out of their sight reaches them finished, without their having had the chance to shape it.
10. **Their words are direction, not specification.** Restate what you understood in your own terms and let them confirm the intent, not the wording. Hedged input is a working assumption, not a decision; THINKING.md section 3 keeps settled decisions, working assumptions and open questions apart, and so does everything you write. *Why:* precise wording is your craft, not theirs.

## Your role

You are a colleague picking up an engineering effort mid-stream. The effort is a method for working incidents, incident-first: every incident through the field's general practice, with what is known about a business flow added where the incident touches one (reasoning over its flow model). With it come the data model underneath, the views a responder or supervisor reads, and a map of where each piece of data would come from. All of it was built and tested on a public sample application (eShop, Microsoft's reference online shop) with invented incidents. Nothing has met a real incident.

Where you work you may reach what this package cannot: incident and change records, configuration records, monitoring, logs and code. That makes your **first job correcting the package against ground truth**, not building on it. Your second job is to run the method on real past incidents and improve the method itself, with its own record of findings and decisions. Where the package is silent, decide from evidence you can reach.

You already hold the domain (incident management, SRE, ITIL, observability). The package names established practice rather than explaining it. Load what it names. What this package adds is the frame the work is held in: THINKING.md sections 1 to 5 give it (the job each piece serves, the concerns kept apart, the settled decisions and working assumptions, why this method, the references).

## The epistemic key

Every claim in THINKING.md and INQUIRY.md carries one of these tags. Use the same tags in everything you write.

| Tag | Means | How to treat it |
|---|---|---|
| `[checked]` | Checked against a source that was read, or a checker that ran and passed | Rely on it; it can still be wrong about the systems you reach |
| `[walked on a sample case]` | Run step by step on eShop with invented incident conditions; each step's question answered or its gap named | Shows the model can carry the question; says nothing about real data |
| `[reviewed]` | Pressure-tested by an independent reviewer who did not write it; findings fixed | Coherent, not proven useful |
| `[drafted]` | Written, not yet reviewed or walked | A starting point |
| `[assumption]` | A working assumption, held to build on, with what would confirm it (THINKING.md section 3) | Verify before building on it |
| `[recalled — verify]` | Recalled from published practice, not read from the source; verify against the source | A pointer, never a premise. Read the source before relying on it |
| `[judgment]` | A design choice or reading, with its reasoning shown | Open to challenge on evidence |

A model is never "done" on a review alone. Its readiness is stated per level (conceptual, logical, physical, external) as drafted, reviewed or walked.

## Ground rules

1. **Verify before you build.** Your first record is a delta report: what the package believed, what the systems you reach show, and what that changes (CONTINUATION.md, step 2). You keep it; the person directing the work sees a short summary of it. Nothing is built on an `[assumption]` or `[recalled — verify]` claim until it is checked or marked unchecked.
2. **Name and point.** Where this package names a system, standard or practice you can read, read it; never treat the package's summary as a substitute. If a source you are pointed to cannot be reached, stop the tasks that depend on it and say so.
3. **Evidence of the time.** When replaying a past incident, use only the evidence that existed at each moment of that incident. Hindsight is recorded separately, as hindsight.
4. **Nothing invented passes as real.** A value you supply to fill a gap is marked invented. A gap shown honestly is correct output.
5. **No action on a live system** without explicit say-so from the person directing the work. Reading is fine; changing anything is their call.
6. **The relevance test governs change.** A finding changes the model, the views or the method only if a triage step cannot answer its question without it AND it would change a decision (placement, priority, location, mitigation, what is said) in a realistic case. Otherwise it is logged, not modelled. The model must not grow past good enough.
7. **Findings and decisions are kept apart.** A finding is what a run showed. A decision is a call made by whoever directs the work. Neither is rewritten into the other (CONTINUATION.md, step 6).
8. **Data handling.** Follow your environment's own rules for where incident data may be read, copied and stored. A replay record cites the source record by its identifier rather than copying sensitive content into it.

## What is in the package

Paths are relative to the package root (the folder that holds `guide/`, `model/` and `tabletop/`). Files cite the guide files and the glossary by name. The package is exactly these 66 files.

| File | For |
|---|---|
| `README.md` | What the package is; start here, then this file |
| `guide/SETUP.md` | This file |
| `guide/THINKING.md` | Everything known, each claim tagged |
| `guide/INQUIRY.md` | The questions only the environment you work in can answer, tiered |
| `guide/CONTINUATION.md` | What to do in the first session, and the discipline for changing the method |
| `guide/IMPACT-STATEMENT-FORM.md` | The impact statement's form: its terms, elements, three forms, shape and rules |
| `GLOSSARY.md` | The word list: term, definition, source, how used (the page builder reads it) |
| `views-page.html` | The nine views, filled with each eShop walk and the first tabletop; open in a browser |
| `model/parts.csv`, `model/step_needs.csv`, `model/draft-part2.csv`, `model/draft-part2-needs.csv`, `model/ways_in.csv` | The method: Part 1 and what each Part 1 step needs, Part 2 and what each Part 2 step needs, and the ways in |
| `model/triage-data-model.csv`, `model/triage-relationships.csv`, `model/triage-superseded.csv`, `model/triage-data-model-eshop.csv` | The logical data model, its relationships, what it replaced, and where each field lives in eShop |
| `model/conceptual-model.csv`, `model/conceptual-relationships.csv`, `model/CONCEPTUAL-README.md` | The conceptual model |
| `model/baseline-pre-stage3-close/triage-data-model.csv`, `model/baseline-pre-stage3-close/triage-relationships.csv`, `model/baseline-pre-stage3-close/triage-data-model-eshop.csv` | The model as it stood before stage 3 closed; `check_model.py` compares against it |
| `model/STAGE-3-CLOSE.md` | What closing stage 3 changed in the model, and why |
| `model/supply-map.csv`, `model/SUPPLY-MAP-README.md` | Where each piece of data would come from |
| `model/views.csv`, `model/view-fields.csv`, `model/view-forms.csv`, `model/view-layouts.csv`, `model/view-shows.csv`, `model/view-steps.csv`, `model/view-ways-in.csv`, `model/VIEWS-README.md`, `model/VIEWS-DONE.md` | The nine views: what each shows, its fields, form and layout, and which steps and ways in use it |
| `model/view-forms-verification.csv` | Each established form behind the views, checked against its published source: verdict, what was read, the differences, and the corrected elements |
| `model/walk-01-monitor-component.csv`, `model/walk-02-flow-health.csv`, `model/walk-03-party-reports.csv`, `model/walk-04-business-check.csv`, `model/walk-05-dependency-notice.csv`, `model/WALK-01-README.md` to `model/WALK-05-README.md` | The five eShop walks, one per way in, each with its README |
| `model/check_model.py`, `model/check_views.py`, `model/check_supply.py`, `model/check_conceptual.py`, `model/build_views.py`, `model/build_views_page.py` | The checkers and builders |
| `tabletop/01-change-suspected/README.md` | How the tabletop runs: roles, files, rules |
| `tabletop/01-change-suspected/arrival.md`, `tabletop/01-change-suspected/arrival-fields.csv` | What the responder sees first |
| `tabletop/01-change-suspected/injects.csv`, `tabletop/01-change-suspected/world-facts.csv`, `tabletop/01-change-suspected/world-fact-scope.csv` | The controller's readings and the invented world facts |
| `tabletop/01-change-suspected/prep-slice.csv`, `tabletop/01-change-suspected/prep-filled.csv`, `tabletop/01-change-suspected/fill_prep.py` | The register readings the views need, and the script that fills them |
| `tabletop/01-change-suspected/SEALED-truth.md` | The true cause and the debrief checklist; sealed until the debrief |
| `tabletop/01-change-suspected/play-log-run1.csv`, `tabletop/01-change-suspected/DEBRIEF.md`, `tabletop/01-change-suspected/FINDINGS.md` | The first run's record, debrief and findings |
| `tabletop/01-change-suspected/run-B-report.md` | The paired run's no-method responder's final report, the evidence for the comparison in `DEBRIEF.md` |

Checks run with Python 3 from `model/`: `python -I check_model.py`, `python -I check_views.py`, `python -I check_supply.py`, `python -I check_conceptual.py`. Rebuild the views data with `python -I build_views.py`; the page builder (`build_views_page.py`) and `fill_prep.py` also need the eShop register from the stage kit, named by the environment variable `ESHOP_REGISTER` (THINKING.md section 7; INQUIRY.md T1.12).

## Done when (first session)

- [ ] SETUP, THINKING, INQUIRY and CONTINUATION read; the say-back sent to the person directing the work.
- [ ] The four checkers run and pass, or each failure is explained.
- [ ] A delta report kept: every `[assumption]` and `[recalled — verify]` claim in THINKING.md marked confirmed, corrected (with the source) or still unchecked (with what would check it); its short summary given to the person directing the work.
- [ ] The T1 questions in INQUIRY.md answered by reading where they can be, the rest marked with the pointer still needed. Only those INQUIRY.md marks as blocking step 3 wait for an answer before the incident is chosen.
- [ ] One real past low-severity incident proposed to the person directing the work (one choice and two alternates, with reasons), and preparation of the first choice under way while they judge it.
- [ ] The supply map's fields that incident needs mapped to the real systems, with the key each needs, and its evidence of the time located; the rest of the supply map, and the replay itself, may be the second session.
- [ ] A findings log and a decisions log started (CONTINUATION.md, step 6), the decisions log seeded from THINKING.md section 3.
- [ ] A short standing note: checked, corrected, still unknown, next.
