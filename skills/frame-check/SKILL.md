---
name: frame-check
description: >
  Active word-choice review pass for human-facing drafts — decks, executive
  documents, talks, stakeholder comms, section/slide titles, takeaway lines.
  Runs the slot test and falsifiability test on the load-bearing words, flags
  purr words (vocabulary that feels substantive but deposits no structure), and
  recommends middle-rung frame-evoking replacements that install a reusable
  mental model in the audience. Use this whenever you are producing or reviewing
  anything an audience will read or hear and you want the words to STICK, not
  just sound good — slide titles, exec summaries, the load-bearing term in a
  claim, a deck's section anchors, a roadmap bullet, a positioning sentence.
  Also use when the user says "/frame-check", "does this land", "this feels
  generic", "make this stick", "is this word doing any work", "check my word
  choice", or when a draft is full of words like "transformative," "robust,"
  "holistic," "seamless," "leverage," "synergy." This is the word-layer sibling
  of /editorial (governance load) and /artifact-review (multi-lens critique) — a
  distinct, single-purpose pass, not a competitor to either.
---

# /frame-check — Frame-Evoking Words Pass

Catch the word that *sounds like insight but transfers no structure* and swap in
one that installs a reusable mental model in the audience.

## The job this serves

Someone is producing a deck, document, talk or message so that its readers
understand something and act on it. One level up, the communication has to leave
the reader holding a model they can use; two levels up, the work behind it gets
decided, adopted or carried out as intended. This skill is the word-level step:
as a review, it runs once the content and structure are settled (after
`editorial` and `artifact-review`, before the piece goes out), or on a single
title or line at any time; while drafting, the same tests guide word choice as
the words are written. It receives a draft, and what the piece is hired to do
where that is known, from the person or the session writing it. It hands that
writer a verdict on each load-bearing word with a proposed swap, and they decide
what to apply. Two results go further back: where no word can fix a claim, a
content gap for whoever owns the claim; and where the anchors together carry no
model, a missing through-line, handed back to the structure step
(`editorial` or `artifact-review`), because no word swap fixes it. Done is not a
clean table: it is a draft whose anchors, taken together, leave the reader with
the model the job needs (the apex back-check below).

Prior art: Fillmore, *Frame Semantics* (1982); Hayakawa, *Language in Thought
and Action* (1939), the abstraction ladder.

**Two stances.** *Generative* — while producing content, choose frame-evoking
words at the keystroke (built-in quality). *Reactive* — review pass over an existing draft (the
procedure below). Same logic, different timing.

---

## When NOT to use

- **Sentence-level clarity** → a separate pass (Gopen and Swan, Williams, Zinsser).
- **Document structure / governance** → `/editorial`.
- **Multi-lens artifact critique** → `/artifact-review`.
- **Internal / repo docs** → audience isn't a human reasoning from your words.

**Incubated vocabulary:** A doc can be out of scope as a whole (session handoff,
planning doc) yet incubate terms destined for a human audience. Check the
audience-bound terms, not the orchestration prose.

---

## The Pass

### Step 0 — State the job

State what this artifact is *hired to do* — not who reads it. The audience is
often unknown (decks get forwarded); role does not dictate need (an executive may
be doing a deep-dive). The job is usually knowable even when readers aren't.

Everything downstream keys off this: register threshold, precondition checks,
and the apex back-check at the end. If the job is genuinely unknown, that is a
finding — surface it.

### Step 1 — Find the load-bearing words

The anchors a claim hangs on: section titles, slide headers, the key term in
each takeaway, any word that would survive into a one-line summary. Skip function
words and already-concrete nouns.

**Never rewrite verbatim quoted source language** — changing someone's quoted words
misrepresents them. But a quote is not exempt from the back-check: when a purr-word
quote IS a load-bearing anchor, surface it as an upstream gap — "the anchor here is
a quote that deposits no structure; consider a framing line of your own around it,
or a different pull-quote" — without touching the quote itself.

### Three verdicts

1. **Frame-evoking** — carries structure (3+ slots). Keep.
2. **Honest descriptive** — labels or characterizes without pretending to be
   structural (a section label, a nav aid, garnish valence around a
   frame-carrying anchor). Fine — leave it.
3. **Purr** — a descriptive word *masquerading as structural content* in a
   load-bearing slot. **The only failure.** Flag it.

The slot test (Step 2) identifies #1. The masquerade test (Step 3) separates #2
from #3.

### Register (set once before judging words)

The job sets the threshold:
- **Decide / endorse / persuade job** → high bar to flag. Conventional valence
  is register itself. Flag only when a low-slot word carries the central claim.
- **Build / understand / implement job** → low bar. A low-slot word in a
  load-bearing slot almost always signals a missing idea.

**Garnish vs. substance** keeps register from becoming a blanket excuse: register
tolerates valence *around* a frame-carrying anchor (garnish). It never excuses a
purr word doing the *central claim's* job (substance).

### Step 2 — Slot test (Fillmore)

For each load-bearing word: *what questions does this word make the audience
expect answers to?*

- `pipeline` → sequence? flow? bottleneck? (3+ slots → **frame-evoking**, done)
- `transformative` → "...in what way?" (0 slots → carry to Step 3)

### Step 3 — Masquerade test (falsifiability, after Popper)

For 0–1 slot words, two questions in order:

1. **Is it load-bearing?** A section label, nav aid, or garnish valence word is
   **honest descriptive → leave it.**
2. **If load-bearing: could a skeptic disagree with the structure, or only the
   praise?** Structure arguable → frame-evoking after all. Only praise arguable →
   **purr → flag.**

**Self-taught terms:** A term defined inline is frame-evoking once taught. A
load-bearing term *not yet taught* is a **precondition risk** (teach it once) —
distinct from purr.

**Strategic ambiguity:** If vagueness seems deliberate, surface the sharper word
and ask ("sharper = X; is this ambiguous on purpose?"). Do not infer strategic
intent or silence the flag on a guess — the real-world cost lives outside the
text.

**General rule:** The pass never invents real-world context to reach a verdict.
Surface the gap and ask.

### Step 4 — Middle-rung swap (Hayakawa)

For each flagged word, propose a replacement on the middle rung of the
abstraction ladder:

- **Too high** = the purr word ("holistic," "robust"). No shape.
- **Too low** = a hi-fi specific. Over-committed.
- **The fix** = frame-evoking with shape that generalizes ("pipeline," "gate,"
  "consolidation").

The frame must be in the audience's repertoire. If no swap exists, the claim
itself has no structure yet — say so. That's a **content gap**, not a word to
polish.

### Step 5 — Altitude check

A frame-evoking word can be wrong-altitude (Hohpe's elevator) — opens slots, but
not the ones this job needs. Note separately; the fix is "raise/lower the frame,"
not "find a frame."

---

## Output

One-line verdict, then a compact table.

```
Frame-check: <N> anchors — <K> frame-evoking, <M> purr (rest honest descriptive); <P> notes.

| Word (in context)          | Verdict            | Slots / why                           | Swap               |
|----------------------------|--------------------|---------------------------------------|---------------------|
| "coverage gate"            | frame-evoking      | both open slots                       | keep                |
| "Structure" (section label)| honest descriptive | nav label — not faking structure      | leave               |
| "transformative platform"  | purr               | "transformative" = 0, praise-only     | "consolidation platform" |
| "altitude" (undefined)     | precondition risk  | frame-evoking if audience holds frame | teach once          |
| "synergy"                  | content gap        | no structural claim underneath        | make claim concrete |
```

**Don't manufacture problems.** A short table is the correct output for good
writing.

### Apex back-check

After the table, return to the Step 0 job statement:

> Do the load-bearing anchors leave the reader holding a reusable model the job
> requires — or just words that each passed individually?

- *Carries a model* — name it. Pass succeeds.
- *No model carried* — say so. The fix is upstream (no through-line), not another
  swap: hand it back to the structure step (`editorial` or `artifact-review`) with
  the job statement and the anchors that failed to add up.

---

## Examples

**Modifier masking a working noun:** "Our transformative observability platform"
→ "platform" frame-evoking, "observability" frame-evoking, "transformative" purr
(0 slots, praise only). Swap: delete it, or name the structural claim —
"consolidated," "real-time."

**Purr word hiding a real claim:** "a holistic approach to incident response" →
"holistic" purr. The claim is about scope or sequence. Swap: "end-to-end
incident response" or "incident lifecycle."

**No swap exists:** "This drives synergy across the org" → no structure
underneath. Not a word problem — name what combines and what it produces.

---

## Scaling

One slide title → inline verdict and swap, no table. Full deck → table over
load-bearing words. Don't audit a 30-page doc word by word — identify the 3–5
load-bearing sections and check those anchors.
