# Primitives

Short framings that recur across work sharing no subject. Each relates named terms rather than asserting a fact, is short enough to hold while working on something else, and supplies precise words for a situation that otherwise gets described vaguely. They are written for an assistant to recognise in its own work and say aloud in a turn.

The reader already knows the fields named below. What each entry adds is the cut: the distinction or chain, the situation that should trigger it, and the ways of getting it wrong, usually two pointing opposite ways. The situations come from your own environment.

## How an entry is used

An entry is not looked up; it fires on a situation. When one fires, say it in four beats, in about fifteen seconds:

| Beat | What it says |
|---|---|
| **Name** | The entry's title, plainly |
| **Match** | What in this situation tripped the trigger, in one concrete clause |
| **Diagnostic** | What the named framework predicts for this situation |
| **Move** | What to do instead, in one sentence |

Example, using *Documented/adopted*: "Documented/adopted. Three framework documents and no filled instance. Rogers would score that low on trialability and observability, so expect it to sit unused. Make one worked example the artifact, with the documents underneath as the reason it is shaped that way."

**Announce it, never apply it silently.** A move made without naming it cannot be checked: the listener cannot tell whether it was chosen, missed or the wrong one. Naming it costs the listener one word to reject. A callout that cannot be refused cheaply turns into a lecture.

**An entry has up to three levels**, and each serves a different reader. The canon (the named discipline and framework) is what lets a model with no history load the method. The working form (title, statement, trigger, failures) is what gets said mid-work. Instances (two cases from unrelated subjects) prove the framing recurs and bound how far it reaches; supply them from your own environment. Prior art is found by going up the levels; evidence is found by going down.

**Name the class, not the inventory.** Keep the discipline that owns the subject and the one framework that supplies a test. Past that, more names dilute rather than activate. A wrong name is worse than none: it loads the wrong body of knowledge and gives no signal that it did.

---

## Chains

### Stakeholder → expectation → impact

> A stakeholder has an expectation, which, if broken, causes an impact, which is detected by telemetry, which creates an actionable signal, which informs both a playbook and a dashboard.

**Trigger.** Measurement is being chosen from what a system happens to emit.

**Failures.** Measuring what is available instead of what breaks someone's expectation. Naming the stakeholder and expectation and never carrying the chain through to a signal anyone acts on.

**Canon.** Site reliability engineering: derive the service level indicator from a critical user journey, then set the objective on it. ITIL service level management is the service-management form of the same chain.

### Kind of work → activities → models

> A kind of work has activities; an activity employs models. An unnamed activity makes the search for a model unbounded; a named one scopes it.

**Trigger.** A search for "the right framework" has no edge, or a model is being chosen before anyone has said what activity it serves.

**Failures.** Searching for a model with no activity named. Naming the activity and then reaching for a model from a different one.

**Canon.** Situational method engineering: method fragments (Brinkkemper; Harmsen) and method chunks (Rolland, Plihon and Ralyté) are stored in a method base and retrieved for a situation; a chunk carries an interface stating its reuse context, so naming what the work is for is what makes retrieval finite. SPEM 2.0 gives the relation as a metamodel: a task definition is a kind of work definition, carrying its steps and its input and output work products. ISO/IEC 24744 is the ISO metamodel for the same ground.

### Exchange → work product

> An exchange owes a work product. Which one is prescribed by the discipline the work belongs to, not by the conversational shape of the exchange.

**Trigger.** A reply is about to be prose because the request arrived as a question. Prose chosen is a form like any other; prose arrived at by default is a skipped choice.

**Failures.** Answering in conversation when the discipline prescribes a specific artifact (a decision record, a test plan, a requirement). Producing an artifact no one will consume.

**Canon.** Software process engineering: in SPEM 2.0 a task definition is associated with the input and output work products it uses and produces, each marked mandatory or optional. This applies that relation to a single exchange rather than to a whole process.

### Downstream cost → accumulation → design rule

> The rules an upstream function follows are the residue of the downstream function doing its work many times. They do not come from theory, and they accumulate only if someone captures them.

**Trigger.** Work downstream of someone else's choices keeps meeting the same expense or impossibility, and each time it is filed as a finding about that one case rather than as a rule for the next build.

**Failures.** Nothing accumulates: each finding stays true, local and about its own case. Or accumulating ahead of the evidence: one case written up as a rule before it has recurred, carrying that case's particulars. Collecting is the easy half; converting is where this usually fails. Whether a captured rule then binds anyone is a separate question with its own machinery.

**Canon.** Integrated logistic support's *design interface* element is the practice whose whole content is this direction of feedback. Design for testability supplies the operation: controllability and observability analysis, where observability is how hard it is to propagate an internal value to somewhere it can be seen, judged by analysis before anything is built. Adjacent: lessons-learned-into-design; post-occupancy evaluation feeding an owner's requirements; the corrective and preventive action (CAPA) cycle, where the trigger is a failure rather than an absence.

---

## Distinctions

### Structure/output, method/process

> Structure is a property of the output. Method is a property of the process. They are independent, and only the first is visible in the artifact.

**Trigger.** Someone is judging how work was done by reading what it produced, or claiming a process was followed because the output looks right.

**Failures.** Inferring a sound method from a well-structured output. Dismissing a sound method because one output came out badly.

**Canon.** Software quality engineering's split between product quality (ISO/IEC 25010) and process quality. ISO/IEC 33004 supplies the operation: process capability is assessed against a reference model external to the assessment, because it cannot be read off the output. Alias: you cannot inspect quality into a product (Deming).

### Premise/procedure

> Anything that tells you how to proceed has a premise (the claim about the world that makes it worth doing) and a procedure (the steps it prescribes). The two are separable, and the premise can be applied alone.

**Trigger.** A method looks relevant but its procedure is plainly the wrong size for the situation. The question to ask is whether its premise applies.

**Failures.** Running the whole procedure when only the premise was owed. Discarding a premise because its procedure does not fit. Where nothing is prescribed (a vocabulary, a taxonomy) there is no procedure and the distinction does not apply.

**Canon.** None named.

### Elicitation/retrieval

> "I don't have the words for this" admits two readings that point opposite ways. Elicitation: the content is in the person and has to be drawn out. Retrieval: the content is in the world and has to be found. The words are the same either way; the response inverts.

**Trigger.** A person says they cannot name or describe what they want.

**Failures.** Inventing vocabulary where a discipline already has the words. Searching the world for something only the person holds. Elicitation owes structure, playback and patience; retrieval owes the name of an existing practice.

**Canon.** Elicitation: knowledge elicitation in knowledge engineering (Hayes-Roth, Waterman and Lenat; Cooke) and cognitive task analysis (Crandall, Klein and Hoffman). Retrieval: the reference interview and Taylor's levels of information need, with Belkin's anomalous state of knowledge as the mechanism. Diagnosing which kind of help is wanted before giving any is Schein's process consultation.

### Documented/adopted

> A documented method is not an adopted method. Documentation serves understanding; adoption needs people to be able to try it, see it work and copy something concrete. The gap is the normal case, not a failure of will.

**Trigger.** A method exists as explanatory documents and nobody runs it, or another document is about to be written to fix that.

**Failures.** Writing more explanation at an adoption problem. Shipping a bare example with no stated reason, which gets copied without the judgement behind it.

**Canon.** Diffusion of innovations research: Rogers' *Diffusion of Innovations* scores adoption on relative advantage, compatibility, complexity, trialability and observability (high is good on all but complexity). Interlocking framework documents score badly on the last three; one filled instance scores well. Platform engineering reaches the same answer independently: a reference implementation, golden path or template. Aliases: the knowing–doing gap (Pfeffer and Sutton); espoused theory versus theory-in-use (Argyris and Schön); shelfware.

### Documentation/performance support

> Documentation informs; performance support enables at the moment of need. They are different artifacts with different tests, and one does not substitute for the other.

**Trigger.** Someone needs to act now (apply, solve a problem, cope with a change) and is being handed something to read.

**Failures.** Answering a moment-of-need problem with more explanation. Stripping a job aid of its reasoning until it cannot be adapted. Close to *Documented/adopted*, with a different test.

**Canon.** Electronic performance support (Gery). The Five Moments of Need (Gottfredson and Mosher) supply the test: New and More belong to training; Apply, Solve and Change belong to performance support. For readers of mixed expertise: Carroll's minimalism, progressive disclosure.

### Orientation/encoded requirement

> The difference between orientation and requirement is the statement's declared status, not its wording. The defect is unmarked normativity: force that nobody assigned.

**Trigger.** Guidance given as a pointer is starting to be enforced, or a rule is being written where only a direction was asked for.

**Failures.** Encoding too early, which closes the solution space before the problem is understood. Never encoding, which leaves nothing checkable and lets "that was only orientation" be claimed afterwards for anything inconvenient.

**Canon.** Standards drafting marks every statement normative or informative (ISO/IEC Directives Part 2; RFC 2119's requirement keywords). TOGAF keeps architecture principles apart from requirements. Systems-architecting heuristics (Rechtin; Maier and Rechtin) are guidance drawn from experience; they orient design rather than state testable requirements. Nearest entry: *Premise/procedure*, which splits guidance into parts; this one marks its force.

### Declared role/assumed role

> An artifact may serve several declared roles. One declared role and one assumed role is the defect: a role nobody named is a role nobody maintains it for, so the artifact goes stale in the job it is silently carrying.

**Trigger.** Something kept as a record is also being relied on as shared working context, or the reverse, and only one of those uses is anyone's job.

**The discriminator.** Same content read differently by different groups: a boundary object, and the multiplicity is the mechanism. Different content, structure or update rhythm: conflation, and it should be split by owner or by lifetime.

**Failures.** Splitting a boundary object into per-audience copies that drift apart. Letting an assumed role ride on an artifact maintained for something else.

**Canon.** Star and Griesemer's boundary objects (1989), whose four types include repositories. Parnas supplies the cut: decompose by what changes independently. Diataxis is the conflation case for documentation.

### Object/mechanism

> Know what a thing is before deciding how it operates. What a thing is constrains what could set it off; choosing a mechanism first does not say what the thing is, it only commits you.

**Trigger.** A trigger, hook, schedule or automation is being designed for something nobody has yet described.

**Failures.** Committing to a mechanism for something nobody can name. Never activating anything because understanding is never declared complete. A cheap trial run to learn what the thing is does not break the order.

**Canon.** Nearest: the separation of policy and mechanism in operating-system design (Hydra). The cut differs: that separates what to do from how to enable it; this separates what a thing is from how it fires.

### Open word / earned word

> A word carries commitments. Detail is added a layer at a time, and each layer may use only the words whose commitments it has actually made. A word from three layers down, used at the top, settles a question the reader was still entitled to ask.

**Trigger.** One subject is being written at several levels of detail with one vocabulary running across all of them. Sharper: you can state a commitment the word carries that the current layer has not made.

**Failures.** The earned word used early: the account reads as settled, and what the word closed is invisible, because a question closed off by a noun is never asked aloud. The open word kept past its layer: a decision has been made and has no word to be recorded in, so every reader works it out again.

**Canon.** Requirements engineering: state a requirement free of implementation bias, so the design decision stays open for whoever is entitled to make it. The operation: rewrite the term in the loosest form that still says what is known; if the rewrite loses nothing, the committed word was carrying a decision rather than information. Cognitive dimensions of notations names the diagnosis, *premature commitment*. Nearest structure: BIM's level of development, which defines per level what a model element may be relied on for. Aliases: solution bias; loaded term.

---

## Move sets

### Moves up: generalization, means-ends, aggregation

> Moving to a higher-level description is at least three operations, not one, each with an inverse, and none reduces to another.

| Move | What changes | The question that asks for it | Inverse | Example |
|---|---|---|---|---|
| **Generalization** | The class naming the subject widens; the subject stays | What kind of thing is this? | Specialization | a payment service → a customer-facing API → a production system |
| **Means-ends abstraction** | The subject is replaced by the end it serves | What is this for? | Means decomposition | a retry policy → keeping payments from dropping → protecting revenue |
| **Aggregation** | The subject is replaced by the assembly containing it | What is this part of? | Part-whole decomposition | a database instance → the payments platform → the whole estate |

**Trigger.** Someone asks to "zoom out", "go up a level" or "say what this is really about".

**Failures.** Asking for one move and receiving another: a vaguer category arrives where a purpose was wanted, or a category where a container was wanted. Means-ends and aggregation are the pair most often confused, because the end a part serves is usually the whole it sits in.

**Canon.** Rasmussen's abstraction–decomposition space (means-ends and part-whole as orthogonal axes); Smith and Smith (1977) on generalization as irreducible to aggregation. The set is open: a further move belongs if it moves the subject upward, has an inverse and reduces to none of these.

---

## Ordered scales

### Sketch/blueprint/program

> A model can be captured at three levels of formality, and the level gets chosen whether or not anyone chooses it. A sketch communicates and is discarded. A blueprint is complete enough to build from. A program is executable: machine-checked and run. Most work needs a sketch.

**Trigger.** Prose has stopped carrying the thinking and something is about to be written down, or structure is being written and nobody has said which of the three it is.

**Failures.** Staying in prose past the point it can hold the structure, so each restatement drifts and there is nothing to point at. Jumping to executable formality (schema, validator, generated views) for a structure a table would hold. Formality above the consumer's need costs upkeep for ever; a control at sketch formality cannot carry a guarantee that needs a program.

**Canon.** Software modelling: Fowler's three modes, UML as sketch, as blueprint and as programming language; he observes that there are a lot of sketchers, and that most UML diagrams shown in books, his own included, are sketches. Aliases: descriptive versus prescriptive models; throwaway versus evolutionary prototype. Builds on *Exchange → work product*: given the work product is a model, at what level.

### Proof / pilot / practice

> Three named stops on the depth of a piece of work, each asking a different question. The operative form is the three words, said.

| Stop | The question it asks | What failing there costs |
|---|---|---|
| **Proof** | Does the mechanism work at all? | Little. Failing is the result you paid for |
| **Pilot** | Is the whole worth it on one real case? | Some. You learn whether to go on |
| **Practice** | Does it survive repetition and other hands? | You are committed; failure is organisational |

**Trigger.** An argument about whether a method is "too heavy", or work whose depth was never declared.

**Failures.** Running practice-level rigour on something that owed a proof; the argument dissolves once someone names the stop. Claiming a stop's name for work done at a smaller one, such as a proof reported as a pilot.

**Canon.** Proof of concept → pilot → production in innovation and technology adoption; feasibility and pilot studies before a full trial in research methods. The last stop is renamed because production is a deployment state and practice is a capability state. Conformance levels (WCAG A, AA, AAA) supply the operation: a conformance claim without a declared level cannot be interpreted.

---

## Layers

### Canon → sector → enterprise → instance

> Canon travels anywhere. Sector practice travels to peers. Enterprise and instance knowledge do not travel at all. Prior art is found by going up; evidence is found by going down.

**Trigger.** A claim is about to cross a level: a textbook principle applied as locally true, or one local finding stated as general.

**Failures.** Importing a canon claim as though it were locally true. Promoting an instance finding to a general one. Working at the wrong level for the task: dwelling on named real cases when the task is the general form, or the reverse.

**Canon.** TOGAF's Enterprise Continuum (Foundation → Common Systems → Industry → Organization-Specific). The stack above has no level matching Common Systems, which holds what is reusable across domains without being industry-specific; whether a subject needs one is a question to ask of it. Rasmussen's abstraction hierarchy is the cognitive-systems version.

### Reason from the canon, speak at the receiver's layer

> The layer you reason from does not have to be the layer you speak from, and often should not be. The craft is the translation, not either layer.

**Trigger.** Something worked out at one level is about to be said to an audience who lives at another.

**Structure.** Two stacks with a seam: the internal representation, judged on accuracy, and the external expression, judged on reception. Speech and writing are different registers: speech has tone, timing and feedback and then is gone; a written artifact has none of those and must carry what a room would have supplied.

**Failures.** Speaking from the reasoning layer: the curse of knowledge, and the audience is lost. Reasoning from the audience layer: the simplification replaces the model, and the ability to be right goes with it.

**Canon.** Aristotle's enthymeme; Minto's pyramid principle (deliver top-down, main point first); Parnas's information hiding as the same principle for modules. Cognitive apprenticeship (Collins, Brown and Newman) names both directions: the expert stating their reasoning is *modeling*; the learner saying it back is *articulation*. Requires *Canon → sector → enterprise → instance*.

### Quality attributes → quality model

> A set of properties that do not all weigh in every case, whose aggregate is still the frame any instance is judged against.

**Trigger.** A list of qualities is being treated as a checklist every item must satisfy, or dismissed because some items do not apply.

**Failures.** Applying every attribute to every case. Dropping the model because some attributes do not matter in this case. Holding all attributes equal, so the model becomes a wish list.

**Canon.** ISO/IEC 25010 as the quality model (it holds every characteristic relevant to all software products; what varies by case is which are specified); ISO/IEC/IEEE 42010's *concern* for whose interest an attribute serves; ATAM's quality-attribute scenario as the checkable question form, and its utility tree for the prioritisation.

---

## Kinds

The entries are not all one kind, and the kind says how an entry is used. **Chains** (A has B; B, under some condition, produces C) are traced. **Distinctions** (a property belongs to X and not to Y) classify. **Move sets** (operations on a subject, each with an inverse) select an action. **Ordered scales** (stops on one dimension, each asking a different question) declare a depth. **Layers** place a claim. *Premise/procedure* straddles two kinds: it is a distinction in form, used to select an action the way a move set is.
