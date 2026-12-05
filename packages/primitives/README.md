# Primitives

`primitives.md` holds nineteen short framings that recur across unrelated work, such as *premise/procedure*, *documented/adopted*, *proof / pilot / practice* and *reason from the canon, speak at the receiver's layer*. Each entry gives the framing in one statement, the situation that should trigger it, and the ways of getting it wrong, usually two pointing opposite ways; nearly all also name the discipline and framework it comes from. The file is written for an assistant: when an entry fits the work in front of it, the assistant names it in the turn, says what in the situation matched, what the framework predicts, and what to do instead, so the person can accept or reject it in one word.

## Install for Claude Code

1. Copy `primitives.md` to `~/.claude/primitives.md` (on Windows, `%USERPROFILE%\.claude\primitives.md`).
2. Add this line to your user-level instructions file, `~/.claude/CLAUDE.md`. Create the file if it does not exist. Put it on a line of its own, as plain text (an import inside a code block is skipped). The `@` imports the file, so Claude Code loads it with your user instructions when a session starts (Cowork desktop sessions skip imports from outside the working directory); an entry can only fire on a situation if the assistant has it in mind already.

   @~/.claude/primitives.md

3. Check it: open a new session, describe a method your team has written up but nobody uses, and ask what to do about it. The reply should name *Documented/adopted* and propose one worked example rather than more documentation.
