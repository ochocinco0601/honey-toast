---
name: safe-to-close
description: Answer the person's housekeeping question about the session in front of them - "safe to close?", "can I close this session", "are we clear to close", "ok to kill this tab", "anything outstanding before I close", "safe to /clear", or "close up" after a debrief that ended Not yet - with Yes or Not yet from the same sweep every time, led by the verdict and the actions that need them. The sweep commits, lands and records only this session's own safe items and removes only what it provably made. Not for handing a session over to be picked up later or on another PC (`/takeover handover`, which also answers `/takeover safe to close "<tab>"` typed in a new tab and ends on its own "Safe to close"), not for another session's tab (takeover, sessions), and not when "close" is ordinary talk (closing an issue, a panel, a loop).
---

# Safe to close

## The job this serves

**One level up:** the person runs many sessions at once and closes each when its work is done. What a session knows is still open (an unsent reply, a running agent, a review it skipped, a follow-up it only mentioned) lives in that session's context and dies when the tab closes. The person cannot see it from outside, so they ask. Without a fixed sweep, each session answers from memory and covers different things. **Two levels up:** nothing is lost at a session boundary, and the person's attention stays on the work, not on tracking what to check before each tab closes. The person treats this as housekeeping: a short, plain check they can ask for without thinking, which runs when asked rather than as an elaborate procedure or something that fires on its own. They close a session when its work is done, and a follow-up that was promised but never recorded is exactly the kind of loss it exists to prevent.

**Its step:** the last check before a tab closes or is cleared. **It receives** the question (or "close up" after a debrief that ended Not yet), this session's own history, git state and the agent list. **It hands on** to the person a verdict and their next actions (something to send, a keep-or-remove choice, a line to paste); to a later session, a one-line record, wherever the effort's work is tracked, for anything promised and unrecorded. **Done for the whole job** is the person closing the tab with nothing left that this session knew about and they did not.

**Grounds:** a short fixed closing list run at the point of handover, in place of each session's memory.

**Beside it:** `/takeover handover` ends a session that is out of context or moving PC, from a fresh tab, and reads the old session's transcript; this skill runs inside the live session, which alone knows what it said but never recorded. The phrases skill's debrief reads this file and goes through the sweep as a check only, changing nothing, and ends with this skill's verdict; this skill runs, and acts, only when invoked: on the question, or on "close up" after that debrief. A takeover also reads this file, to check another session from outside for the same kinds of item, under its own rules for acting on a session that is not its own. So this sweep's kinds of item are the one list all three use. Asked "safe to close?" by a session already short of context, run the sweep if it can finish; if it cannot, say Not yet and give the `/takeover handover` line instead.

## The sweep

Run all of it every time, in this order. Step 1 is one pass over the person's messages and this session's own replies, listing each ask and each "I will", "should" or "noticed" with what became of it; steps 2, 6 and 7 use it. Steps 3 to 5 are commands or file checks.

1. **The pass.** Done first. Its list feeds steps 2, 6 and 7.
2. **Record.** For each promised, proposed or noticed follow-up that no tracker item, record or memory holds: add one line where the effort's own record (its README or notes) says its work is tracked: an issue tracker, a work-item store, or the README itself, written with that tracker's own steps. If the record names no tracker, or the place cannot take one line, do not guess: name the follow-up under "Needs you". Before editing a file (a README), check its `git status`: if it already has changes the session did not make, leave it and name the follow-up under "Needs you".
3. **Land.** Commit this session's finished edits by naming the paths (`git add -- <paths>`, needed for new files, then `git commit -m "..." -- <paths>`), never `git add -A`, and never sweep in changes that were already there when the session began (name them as untouched). Then land them the way this repo's own instructions say work is landed (for example pushed to its main branch, or pushed to the session's own branch for review); if those instructions say nothing, commit only and do not push. Never force-push; if a push is rejected, fetch, rebase, keep both sides' changes and push again. Check it: `git status` is clean for this session's paths in every case; when the instructions push, also fetch and confirm that `git diff <the branch pushed to, as the remote has it> HEAD --stat -- <this session's paths>` is empty (for a push to main, `origin/main`). Landed means committed for a commit-only repo, and committed and on the pushed branch otherwise; anything short of that is "Not yet". Edits the session left unfinished are not committed: they are "Not yet", with what remains, unless the resume line names them.
4. **Leftovers.** Remove only what this session's own tool calls show it created, that nothing tracked cites, and that is finished: scratch files and temporary folders. Never remove a worktree or branch: leave it (with `ExitWorktree` `keep` when leaving one), and leave clearing finished ones to whatever cleanup the repo's instructions name. List this session's worktrees under "Left alone" with whether their content has landed. Anything else, including entries made in live systems (saved logins, drafts), is named under "Needs you" and left.
5. **Agents and background work.** `ListAgents` lists the subagents this session launched; its own tool calls and task notifications show any background command it started (`run_in_background`) and whether it finished. A running agent dies with the tab: say what that costs and what to wait for. A finished report not yet read is read now.
6. **Review.** When the project's instructions require a review for work this session did (for example a skill or agent definition reviewed through the commanders-intent skill: an independent review and a passing re-check), or the session itself called work subject to a review, a review report must exist whose last re-check came after the last edit to the reviewed files themselves (file times; not the review reports kept beside them, which would otherwise make the check loop). A report only in the scratchpad is a loose end, because the record is part of the work and the scratchpad does not survive: commit it beside the work or under the effort, or name the commit message that carries its verdict. No review: "Not yet", the action being the review.
7. **Waiting on the person.** Replies, messages, issues or decisions this session drafted or asked for that they have not sent or answered, as paste-ready text. List a detail only if resolving it would change what they do. Then the resume line, only if the work continues in a new tab or the question was about `/clear`: the line to paste, naming the issue or record, and the worktree if one holds the work.

## The answer

Open with the verdict in the first words.

- **Not yet** if anything remains that this session can still settle: work not landed, a review not done, an unread agent report, an unrecorded follow-up it could not record, or a running agent that would be lost. Say the first as the reason; every one is also listed below with its fix.
- **Yes** if only the person's own sends and decisions remain, or nothing does. When the work continues in a new tab or after `/clear`, unfinished work that the resume line names, with its place (a worktree or record), does not make it Not yet.

If the sweep found anything from steps 2 to 7 that this session had not already told the person before the question, say so in one line straight after the verdict: **Missed:** and the items. That line is the miss the Limits section refers to.

Then, each with its action or paste-ready text directly under it, names spelled out in full (the person reads cold across sessions):

- **Needs you:** every remaining item from steps 2 to 7, each with its fix. "Nothing" if none.
- **Did for you:** what steps 2 to 4 committed, pushed, recorded or removed, one line each.
- **Left alone:** what stays and why (changes there before the session, other sessions' worktrees, this session's kept worktrees, kept scratch).
- **Resume:** the line from step 7, if any.

A clean session says so in two or three lines, with no recap of its work.

## Limits

- It is a backstop, not the main control. Sessions are already expected to keep their own loose ends and say what is open without being asked. If this sweep turns up something the session had not already reported, say so in one line as a miss.
- It lands work only where this repo's own instructions say, and never pushes anywhere else or force-pushes. It never touches another session's worktree, never removes a worktree or branch, and never changes a live system.
