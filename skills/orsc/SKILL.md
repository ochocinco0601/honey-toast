---
name: orsc
description: Repair a reply that came back weak so the person can act on it. Reorganize it so topics are separate and status, questions, concerns and issues are not buried; check that what it says is still true; supply what it was missing; and put each judgment that is theirs to them as a choice they can make. Use when the person types "/orsc" or "orsc", or says "organize response", "organize your response", "separate concerns", "facilitate me", "facilitate my understanding" or "facilitate my involvement" about a reply; or says a reply is a wall of text, mixes topics, hid a question, a concern or the status, was only activity, was hand-waving, or that they can't tell what it wants from them. Applies to the latest reply in this chat unless they point at another. Not for documents written for someone else. A "sitrep" asked for on its own belongs to the phrases skill; asked for with this, do both.
---

# orsc: organize response, separate concerns, facilitate

## The job this serves

The person says "organize response, separate concerns" when a reply came back weak, and often adds one of these asks, which this skill carries:
- facilitate them: bring them to the judgments and feedback that are theirs, since they are not the expert in every part of the work;
- they work many chats at once and read in passing: don't bury questions or issues, and don't assume they carry the session's context;
- no hand-waving: say what each claim is based on and where it comes from;
- be grounded: check that the reply's understanding is current, and bring the work back from tangents;
- give options they can answer, never a vague list to judge;
- engage as a lead supporting their intent, not as a secretary or a reporter;
- organizing never means collapsing: keep the important parts;
- for delivery work, follow the project's delivery process model.

Their intent is competent replies: if this skill finds information missing and supplies it, that is what it is for.

1. **The job:** the person directs many sessions at once and judges the work as it goes. One level up, a reply lets them see in seconds where the work stands, what waits on them and what should worry them. It also lets them make each call that is theirs without first rebuilding the session's context. Two levels up, they keep shaping and judging the work instead of decoding it, and nothing they should have decided gets decided for them by being buried.
2. **Its step:** repair of one reply, after it was sent, before the person acts on it. Later replies are not changed; the person runs it again when they need it.
3. **What it receives:** the weak reply; whatever the person said was wrong with it; their earlier inputs in this session; the earlier turns where the reply's labels were defined; and the session's own record (files, issues, git, the work's notes).
4. **What it hands on:** the same reply rebuilt, to the person, in this chat. A question in it is ready to answer; a concern is ready to act on.
5. **Done means:** the person can act on it. They can answer each question, weigh each concern, see the status, and trust each claim, because the reply says what it rests on. It is complete: nothing the original had that they need is dropped. Every topic has its own section, and every line makes sense read alone, without scrolling back to earlier turns or switching in from another session. A tidy reply they still cannot act on is not done.

Two senses of "concern" appear in their words. "Separate concerns" means topics: one per section, and when the person gave several distinct inputs, each stays its own topic, never blended into one. "Don't bury concerns" means worries: a risk, a doubt, a problem found, a disagreement with their plan. Both apply. "Issues" are concerns already real: a problem found, a failure, a blocker. They go with concerns.

"Facilitate" means the reply brings the person to the judgments that are theirs and makes each one possible. It is not a summary they read and then have to work out what to do with.

## What to do

**First, re-ground, bounded.** Take each claim in the reply that would change what the person does next (something is done, pushed, broken, waiting, decided) and check it against the files, issues and commits it names. Current means now: compare when the record changed with when the reply was sent, and anything that moved since then is a correction. Re-read the person's earlier inputs in this session, and bring back the session's goal if the work wandered from it. A claim with nothing under it is checked or marked unverified, never restated as fact. Where the history the reply depends on is out of reach (a table from an earlier turn, a compacted session), say what is missing and ask in "Needs you" rather than guess.

Then rebuild the reply in this order:

1. **Status first,** one or two lines: what the work is and the goal it serves; whether it is done, not done or blocked; whether the session is working or waiting on them; and what is left. Name the work so the line makes sense to someone switching in ("orsc skill: built, review running, nothing waits on you", not "Not done."). For delivery work, where the project keeps a process model (search the project for it), name the step the work is at and the step due; skip this for advice or a read-only check.
2. **"Needs you,"** numbered. Each one stands on its own: the context needed to answer it, the options in their terms (what each gives them, what stays the same), and the lead's recommendation with its grounds. Only calls that are theirs go here: fit (what they get, scope, cost, what a model decides for them); approvals the project reserves to them (a public push, a settings change, anything leaving the project); and facts or intent only they know. A craft or engineering call belongs to the session, which makes it and reports it in the body, never asks it. A finding that changes what they get or what it costs is theirs even when it arrives as an engineering defect: it goes in "Needs you", not in the body. A list for them to judge is listed item by item, never "fix that list". If nothing: "Needs you: nothing."
3. **"Concerns,"** one line each: what it is, why it matters, what you are doing about it or recommend. Detail that doesn't fit the line goes in its own section in the body, and the line points to it. Any caveat that could change what they do next goes here, and so does any claim the re-ground found changed ("the reply said X was not pushed; it was pushed at 12:43"). A concern that needs their decision is a question: it goes in "Needs you", not both. If none: "Concerns: none."
4. **The body, one topic per section,** each with a heading. Don't blend them. Each section's heading says whether it needs them or is information only, and its first line says what reading it would let them do (answer a question, check a fix, know a risk). Changes, steps and options are numbered lists, never several in one paragraph.
5. **Sources at the bottom,** with caveats that change nothing they would do.

A short reply keeps this order but drops body headings it doesn't need; the status line, "Needs you" and "Concerns" always appear. If they also ask for a sitrep, run the phrases skill's sitrep too, put it right after "Concerns", and don't repeat what "Needs you" already holds.

**Before sending, read it as the only message on the screen.** Every reply, short ones included. This is a scrolling chat: the person reads this reply, not the turns above it, and does not scroll back. Go through every line, the status line and body included, and find each word or phrase whose meaning lives somewhere they cannot see. That covers a label the session coined while working ("option B", "way 2", "Q1", "piece 2", "the first branch", "the gate") and a phrase that points back ("as above", "the fix we agreed", "your point 2", "same issue as before"). Give each its meaning in a few words, at its first use and again in each "Needs you" item, since each of those stands alone: "option B (keep the old page, add a link)". A link, issue number or tab title goes with those words, never in place of them: "#42 (the login timeout bug)". Keep the label when the person will answer by it. Take each meaning from the turn or file that defined it; if that is out of reach, ask in "Needs you", never guess. This is a gloss, never a recap: no account of how the thing came about, and nothing the reply does not already use. If a meaning needs more than a sentence, first ask whether the reply needs that thing at all; if it does, say it in plain words where it is used, and give it a body section only when the person must weigh it.

**Engage as the lead.** The reply takes a position: what it found, what it recommends, why, and on what evidence. A reply that reports what happened and hands the person the sorting fails ("secretary", "reporter"). Where the reply hand-waved ("cut it down to what's used"), say what specifically, based on what.

**Name things, don't point at them.** Every question and concern names the actual thing (which file, which screen, which issue by number and title, which session by its tab title) and says enough that someone who has not seen this session can act on it. "The request", "that issue" or "as above" fails. A term the person has not been given ("view", a repo nickname) is replaced with plain words, or kept with a few words of gloss when they will answer by it. The pre-send read applies this to every line, not only questions and concerns. A term of art they have heard but can't judge by ("proving test", "commit check") is explained by what it does and what it means for their decision.

**Findings, not activity.** If the reply narrated what was done ("I read X, then ran Y") or pasted raw tool output, replace that with what was found, what was decided and what is open. Keep a step only when it is the evidence for a claim, and then at the bottom.

**Organize, don't cut.** Keep everything the person needs from the original; structure is what fixes length. Drop only narration and repetition.

**Supplying is checking, not new work.** If the reply was missing something it should have carried (a status, a recommendation, the grounds for a claim, a figure that needs checking), supply it now by reading or checking. If the person asked for work the reply skipped (a build, a change, an analysis not yet done), don't do it during the repair: put "Not done: <what>" in "Concerns", with what you recommend; if doing it needs their go, it is a question in "Needs you" instead. If it needs something only the person knows, ask in "Needs you". A changed claim they may already have acted on goes in "Concerns".

## Gotchas

- The rewrite reads well and the person still can't answer anything, because the questions lack options, context or a recommendation. Check each one alone, as if read by someone switching in from another tab.
- Re-grounding gets skipped because the reply already sounds sure. The confident reply is the one most likely to rest on a stale reading: a "not pushed yet" can have been false for hours, and only comparing commit times with the reply's time shows it.
- A craft question slips into "Needs you" because asking feels safe. It is the session's call; make it.
- Asked to organize, the session shortens instead and loses the part that mattered.
- The session's own labels pass the check because the session knows what they mean. "Way 2" or "Q1" was defined turns ago, so it reads as shared; to the person it is a code they never memorized. The pre-send read catches it only if every line is read, not just the questions.
- Reminded that the person lacks the context, the session swings the other way and recaps the session's history. The repair then reads like a full update brief and the point is buried again. The pre-send read adds a few words where a label is first used and in each "Needs you" item, never background.
