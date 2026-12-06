"""Print what a taking-over session needs from another session's transcript.

Prints every message the person typed, in order and in local time, including messages typed while
Claude was busy (stored as queued commands, which a plain read misses), slash commands with their
arguments, pasted text (marked) and images (as a placeholder); then messages other sessions sent in,
and, in a session another session or program launched, the prompts it was launched with (labelled);
then Claude's last replies. Harness-injected text, tool output and subagent reports are left out.
If the transcript continues an earlier session, says so.

usage: python -I read_session.py <transcript.jsonl> [--replies N] [--reply-chars N] [--person-chars N]
                                 [--context CHARS]
"""
import argparse
import json
import re
import sys
from datetime import datetime

TAGS = re.compile(r"<(ide_selection|ide_opened_file|system-reminder|ide_diagnostics)>.*?</\1>", re.S)
PASTED = re.compile(r"<pasted_content[^>]*>\n?(.*?)\n?</pasted_content[^>]*>", re.S)
CMD_NAME = re.compile(r"<command-name>(.*?)</command-name>", re.S)
CMD_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
SKIP = ("Caveat:", "[SYSTEM NOTIFICATION", "[Request interrupted by user", "[Cross-session delivery notice]")
# a block that is wholly one tagged element is harness text (browser instructions, command output);
# a typed message that merely starts with "<" is kept
HARNESS_BLOCK = re.compile(r"<([a-z][\w-]*)[^>]*>.*</\1>\s*", re.S)
CONTINUED = "This session is being continued"
OTHER = "Another Claude session"
SUBAGENT = "<agent-message from="
LAUNCHER = "[Sent by the session or program that launched this session, not typed by the person]"
# Who sent a message is read from Claude Code's own, undocumented "origin" label; the values below were
# those Claude Code writes as of 2.1.336. Anything else is shown apart and warned about.
KNOWN_KINDS = ("human", "peer", "task-notification")


def local(ts):
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone().strftime("%Y-%m-%d %H:%M")
    except ValueError:
        return ts[:16]


def text_of(content, person=False):
    """The record's text. With person=True, block by block: harness blocks dropped, pasted text and
    images marked, so a typed block survives a harness block joined to it."""
    if isinstance(content, str):
        content = [{"type": "text", "text": content}]
    if not isinstance(content, list):
        return ""
    if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in content):
        return ""
    out = []
    for x in content:
        if not isinstance(x, dict):
            continue
        if x.get("type") == "image" and person:
            out.append("[image]")
        if x.get("type") != "text":
            continue
        t = x.get("text", "")
        if person:
            t = PASTED.sub(lambda m: f"[pasted]\n{m.group(1)}\n[end of pasted]", TAGS.sub("", t)).strip()
            if (t.startswith(SKIP) or HARNESS_BLOCK.fullmatch(t)) and not CMD_NAME.search(t):
                continue
        out.append(t)
    return "\n".join(out)


def classify(r):
    """('person' | 'other' | 'continued', text, key), or None."""
    if r.get("isSidechain"):
        return None
    if r.get("type") == "user":
        content, origin, key = (r.get("message") or {}).get("content"), r.get("origin") or {}, r.get("uuid")
    elif r.get("type") == "attachment" and (r.get("attachment") or {}).get("type") == "queued_command":
        a = r["attachment"]
        content, origin, key = a.get("prompt"), a.get("origin") or {}, a.get("source_uuid")
        if origin.get("kind") == "task-notification":
            return None
        if origin.get("kind") not in ("human", "peer"):
            t = TAGS.sub("", text_of(content) or "").strip()
            return ("unlabelled", t, key) if t and not t.startswith(SKIP) else None
    else:
        return None
    t = TAGS.sub("", text_of(content) or "").strip()
    # before any isMeta filtering: a compaction summary may be stored as an isMeta record
    if r.get("isCompactSummary") or t.startswith(CONTINUED):
        return "continued", t, key
    kind = origin.get("kind")
    # other sessions' messages: origin peer (or, without an origin, a record in OTHER's words);
    # subagent reports (an agent id as sender) are left out entirely
    if kind == "peer" or (not kind and t.startswith(OTHER)):
        if origin.get("senderTaskId") or SUBAGENT in t[:200]:
            return None
        return ("other", t, origin.get("msg_id") or key) if t else None
    if r.get("isMeta"):
        return None
    if kind and kind not in KNOWN_KINDS:
        return ("unlabelled", t, key) if t else None
    if kind not in (None, "human"):
        return None
    if not kind and r.get("turnOrigin") == "sdk":
        return ("other", f"{LAUNCHER}\n{t}", key) if t else None
    t = text_of(content, person=True).strip()
    name = CMD_NAME.search(t)
    if name:
        args = CMD_ARGS.search(t)
        t = f"{name.group(1).strip()} {args.group(1).strip() if args else ''}".strip()
    if not t:
        return None
    # the person's typed messages carry origin "human"; a message without one is a slash command or is listed as sender unknown
    if not kind and not name:
        return "unlabelled", t, key
    return "person", t, key


def cut(t, n):
    return t if len(t) <= n else t[:n] + f"\n[cut: {len(t) - n} more characters]"


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("transcript")
    ap.add_argument("--replies", type=int, default=6, help="how many of Claude's last replies to print")
    ap.add_argument("--reply-chars", type=int, default=4000)
    ap.add_argument("--person-chars", type=int, default=3000)
    ap.add_argument("--context", type=int, default=0, metavar="CHARS",
                    help="also print the start of Claude's reply just before each of the person's messages")
    a = ap.parse_args(argv)

    found = {"person": [], "other": [], "continued": [], "unlabelled": []}
    replies, seen, versions = [], set(), set()
    for line in open(a.transcript, encoding="utf-8", errors="replace"):
        try:
            r = json.loads(line)
        except ValueError:
            continue
        if not isinstance(r, dict):
            continue
        ts = r.get("timestamp") or ""
        if r.get("version"):
            versions.add(r["version"])
        c = classify(r)
        if c:
            kind, t, key = c
            # one message, one key: a record's uuid, a queued command's source_uuid, a peer's msg_id.
            # Never words: the same words typed twice are two messages.
            if key is None or key not in seen:
                seen.add(key)
                if kind == "person" and a.context and replies:
                    when = "While Claude was working, it last said" if r.get("type") == "attachment" else "Before it, Claude"
                    t = f"[{when}: {cut(replies[-1][1], a.context)}]\n\n{t}"
                found[kind].append((local(ts), t))
            continue
        if r.get("type") == "assistant" and not r.get("isSidechain"):
            t = text_of((r.get("message") or {}).get("content")).strip()
            if t:
                replies.append((local(ts), t))

    out = sys.stdout
    out.write(f"Times are local ({datetime.now().astimezone().tzname()}).\n\n")
    if found["unlabelled"]:
        out.write(f"# WARNING: {len(found['unlabelled'])} message(s) without a sender label this script knows\n\n"
                  "Claude Code's transcript format may have changed (written by Claude Code "
                  f"{', '.join(sorted(versions)) or 'unknown version'}). These are listed apart below, "
                  "under 'Sender unknown'. Do not attribute them to the person; tell the person this "
                  "script needs re-checking against the new format.\n\n")
    if found["continued"]:
        out.write("# Continued from an earlier session\n\n")
        for ts, t in found["continued"]:
            out.write(f"## {ts}\n{cut(t, 300)}\n\n")
    out.write(f"# Person's messages ({len(found['person'])})\n\n")
    for ts, t in found["person"]:
        out.write(f"## {ts}\n{cut(t, a.person_chars)}\n\n")
    if found["other"]:
        out.write(f"# Messages from other sessions ({len(found['other'])})\n\n")
        for ts, t in found["other"]:
            out.write(f"## {ts}\n{cut(t, 1500)}\n\n")
    if found["unlabelled"]:
        out.write(f"# Sender unknown ({len(found['unlabelled'])})\n\n")
        for ts, t in found["unlabelled"]:
            out.write(f"## {ts}\n{cut(t, 1500)}\n\n")
    out.write(f"# Claude's last {min(a.replies, len(replies))} replies (of {len(replies)})\n\n")
    for ts, t in replies[max(0, len(replies) - a.replies):]:
        out.write(f"## {ts}\n{cut(t, a.reply_chars)}\n\n")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main(sys.argv[1:])
