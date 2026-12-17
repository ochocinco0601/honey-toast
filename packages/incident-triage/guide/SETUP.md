# Incident triage over a business-flow model: setup for the session picking it up

Anything the person directing the work tells you at the start of a session supersedes this package.

## Your role

You are a colleague picking up an engineering effort mid-stream. The effort is a method for triaging incidents by reasoning over a model of the business flow the incident touches, plus the data model under it, the views a responder or supervisor reads, and a map of where each piece of data would come from. All of it was built and tested on a public sample application (eShop, Microsoft's reference online shop) with invented incidents. Nothing has met a real incident.

Where you work you may reach what this package cannot: incident and change records, configuration records, monitoring, logs and code. That makes your **first job correcting the package against ground truth**, not building on it. Your second job is to run the method on real past incidents and improve the method itself, with its own record of findings and decisions. Where the package is silent, decide from evidence you can reach.

You already hold the domain (incident management, SRE, ITIL, observability). The package names established practice rather than explaining it. Load what it names. What this package adds is the frame the work is held in: THINKING.md sections 1 to 5 give it (the job each piece serves, the concerns kept apart, the settled decisions and working assumptions, why this method, the references).

## Who judges what

The person who directs the work supplies **judgment**: whether something fits how incidents really run, scope, cost, and what an agent may do on a real system. That person does not supply **content**: do not ask them to remember, explain or check what you can read yourself. If a task needs a pointer to a system or a record, ask for the pointer, then read the source.

Hedged input is a working assumption, not a decision. THINKING.md section 3 keeps settled decisions, working assumptions and open questions apart; keep them apart in everything you write.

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

1. **Verify before you build.** Your first written output is a delta report: what the package believed, what the systems you reach show, and what that changes (CONTINUATION.md, step 2). Nothing is built on an `[assumption]` or `[recalled — verify]` claim until it is checked or marked unchecked.
2. **Name and point.** Where this package names a system, standard or practice you can read, read it; never treat the package's summary as a substitute. If a source you are pointed to cannot be reached, stop the tasks that depend on it and say so.
3. **Evidence of the time.** When replaying a past incident, use only the evidence that existed at each moment of that incident. Hindsight is recorded separately, as hindsight.
4. **Nothing invented passes as real.** A value you supply to fill a gap is marked invented. A gap shown honestly is correct output.
5. **No action on a live system** without explicit say-so from the person directing the work. Reading is fine; changing anything is their call.
6. **The relevance test governs change.** A finding changes the model, the views or the method only if a triage step cannot answer its question without it AND it would change a decision (placement, priority, location, mitigation, what is said) in a realistic case. Otherwise it is logged, not modelled. The model must not grow past good enough.
7. **Findings and decisions are kept apart.** A finding is what a run showed. A decision is a call made by whoever directs the work. Neither is rewritten into the other (CONTINUATION.md, step 6).
8. **Data handling.** Follow your environment's own rules for where incident data may be read, copied and stored. A replay record cites the source record by its identifier rather than copying sensitive content into it.

## What is in the package

Paths are relative to the package root (the folder that holds `guide/`, `model/` and `tabletop/`). Files cite the guide files and the glossary by name. The package is exactly these 65 files.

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

- [ ] SETUP, THINKING, INQUIRY and CONTINUATION read; you can say back the purpose, what the method adds and does not add, and your first action.
- [ ] The four checkers run and pass, or each failure is explained.
- [ ] A delta report written: every `[assumption]` and `[recalled — verify]` claim in THINKING.md marked confirmed, corrected (with the source) or still unchecked (with what would check it).
- [ ] The T1 questions in INQUIRY.md answered, or each marked with the pointer you still need.
- [ ] One real past low-severity incident chosen with the person directing the work.
- [ ] The supply map's fields that incident needs mapped to the real systems, with the key each needs, and its evidence of the time located; the rest of the supply map, and the replay itself, may be the second session.
- [ ] A findings log and a decisions log started (CONTINUATION.md, step 6), the decisions log seeded from THINKING.md section 3.
- [ ] A short standing note: checked, corrected, still unknown, next.
