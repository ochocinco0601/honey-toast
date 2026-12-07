# Primitives

`primitives.md` holds nineteen short framings that recur across unrelated work, such as *premise/procedure*, *documented/adopted*, *proof / pilot / practice* and *reason from the canon, speak at the receiver's layer*. Each entry gives the framing in one statement, the situation that should trigger it, and the ways of getting it wrong, usually two pointing opposite ways; nearly all also name the discipline and framework it comes from. The file is written for an assistant: when you ask whether the primitives have anything for the situation in front of you, the assistant opens the file, names the entry that fits, says what in the situation matched, what the framework predicts, and what to do instead, so you can accept or reject it in one word.

## Install for Claude Code

1. Copy `primitives.md` to `~/.claude/primitives.md` (on Windows, `%USERPROFILE%\.claude\primitives.md`).
2. Add this line to your user-level instructions file, `~/.claude/CLAUDE.md`. Create the file if it does not exist.

   > Primitives (framings to check when I ask whether the primitives have anything for this): `~/.claude/primitives.md`

   The path is in backticks, so the line points at the file rather than importing it: the file is read only when you ask, and adds nothing to a session's context until then.

3. Check it: open a new session, describe a method your team has written up but nobody uses, and ask whether the primitives have anything for this. The reply should open `primitives.md`, name *Documented/adopted* and propose one worked example rather than more documentation.
