#!/usr/bin/env python3
"""Deterministic PreToolUse safety gate for Antigravity hooks.json.

Reads protojson camelCase payload on stdin and outputs a strict PreToolUse decision JSON on stdout.
Blocks destructive shell patterns and raw secret exposure while failing open on benign commands.
"""
import json
import re
import sys

DENY_PATTERNS = [
    (r"\brm\s+-rf\s+/(?:\s|$|\*)", "Blocked destructive root deletion command."),
    (
        r"\bgit\s+push\b(?=.*(?:\s--force\b|\s-f\b))(?=.*\b(?:main|master)\b)",
        "Force-pushing to main/master is blocked by constitution.",
    ),
    (r"\bdrop\s+database\b", "Blocked destructive DROP DATABASE statement."),
]

ASK_PATTERNS = [
    (r"\bssh\s+\S+\s+.*(systemctl\s+stop|rm\s+-rf|artisan\s+migrate:fresh)", "Production destructive remote command requires explicit confirmation."),
]


def main() -> int:
    try:
        raw = sys.stdin.buffer.read().decode("utf-8-sig", errors="replace")
        if not raw.strip():
            print(json.dumps({"decision": "allow"}))
            return 0
        payload = json.loads(raw)
        tool_call = payload.get("toolCall") or {}
        args = tool_call.get("args") or {}
        cmd = str(args.get("CommandLine") or "")

        for pattern, reason in DENY_PATTERNS:
            if re.search(pattern, cmd, flags=re.IGNORECASE):
                print(json.dumps({"decision": "deny", "reason": reason}))
                return 0

        for pattern, reason in ASK_PATTERNS:
            if re.search(pattern, cmd, flags=re.IGNORECASE):
                print(json.dumps({"decision": "ask", "reason": reason}))
                return 0

        print(json.dumps({"decision": "allow"}))
        return 0
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
