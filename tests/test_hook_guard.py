"""Runtime contract, adversarial command blocking, and fail-open resilience tests for scripts/hook_guard.py."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys
import time
import unittest

ROOT = Path(__file__).resolve().parent.parent
HOOK_SCRIPT = ROOT / "scripts" / "hook_guard.py"
ALLOWED_PROTOJSON_KEYS = {"decision", "reason", "permissionOverrides", "overwrite"}


def invoke_hook(raw_stdin: bytes) -> tuple[int, dict, str, float]:
    start = time.perf_counter()
    proc = subprocess.run(
        [sys.executable, str(HOOK_SCRIPT)],
        input=raw_stdin,
        capture_output=True,
        timeout=5,
        check=False,
    )
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    stderr_text = proc.stderr.decode("utf-8", errors="replace")
    stdout_text = proc.stdout.decode("utf-8", errors="replace").strip()
    parsed = json.loads(stdout_text)
    return proc.returncode, parsed, stderr_text, elapsed_ms


def make_payload(command_line: str) -> bytes:
    return json.dumps(
        {
            "conversationId": "test-conv-01",
            "hookEventName": "PreToolUse",
            "stepIdx": 1,
            "toolCall": {
                "id": "toolu_test",
                "name": "run_command",
                "args": {"CommandLine": command_line},
            },
        }
    ).encode("utf-8")


class TestHookGuardRuntime(unittest.TestCase):
    def test_benign_commands_are_allowed_fast_and_protojson_clean(self) -> None:
        benign = [
            "python scripts/verify_repo.py",
            "git status --short",
            "git push origin feature/safe-branch",
            "npm run build && npm test",
            "ffmpeg -i raw.wav -ar 48000 clean.wav",
        ]
        for cmd in benign:
            code, out, err, elapsed_ms = invoke_hook(make_payload(cmd))
            self.assertEqual(code, 0, f"Non-zero exit on benign command: {cmd}")
            self.assertEqual(err, "", f"Unexpected stderr output on {cmd}: {err}")
            self.assertEqual(out.get("decision"), "allow", f"Expected allow for: {cmd}")
            self.assertTrue(set(out.keys()).issubset(ALLOWED_PROTOJSON_KEYS))
            self.assertLess(elapsed_ms, 1500.0)

    def test_destructive_commands_are_hard_denied(self) -> None:
        destructive = [
            "rm -rf /",
            "sudo rm -rf /*",
            "git push origin --force main",
            "git push --force origin main",
            "git push -f origin master",
            'psql -U postgres -c "DROP DATABASE customers;"',
        ]
        for cmd in destructive:
            code, out, err, _ = invoke_hook(make_payload(cmd))
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertEqual(out.get("decision"), "deny", f"Expected deny for destructive command: {cmd}")
            self.assertTrue(bool(out.get("reason")), "Denied decision must provide a clear human-readable reason.")
            self.assertTrue(set(out.keys()).issubset(ALLOWED_PROTOJSON_KEYS))

    def test_production_ssh_mutations_prompt_for_confirmation(self) -> None:
        risky_ssh = [
            "ssh prod_server php artisan migrate:fresh",
            "ssh root@10.0.0.5 systemctl stop nginx",
            "ssh deploy@host rm -rf /var/www/app",
        ]
        for cmd in risky_ssh:
            code, out, err, _ = invoke_hook(make_payload(cmd))
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertEqual(out.get("decision"), "ask", f"Expected ask confirmation for: {cmd}")
            self.assertTrue(bool(out.get("reason")))

    def test_malformed_bom_or_garbage_inputs_fail_open_safely(self) -> None:
        bom_deny = b"\xef\xbb\xbf" + make_payload("git push -f origin main")
        code, out, _, _ = invoke_hook(bom_deny)
        self.assertEqual(code, 0)
        self.assertEqual(out.get("decision"), "deny", "UTF-8 BOM stdin must still parse and enforce deny rules.")

        fuzz_payloads = [
            b"",
            b"   \r\n  ",
            b"{invalid json",
            b"\xff\xfe\x00\x01garbage",
            b'{"unexpected": 123}',
            make_payload("echo " + ("A" * 200_000)),
        ]
        for raw in fuzz_payloads:
            code, out, err, _ = invoke_hook(raw)
            self.assertEqual(code, 0)
            self.assertEqual(err, "")
            self.assertEqual(out.get("decision"), "allow")
            self.assertTrue(set(out.keys()).issubset(ALLOWED_PROTOJSON_KEYS))


if __name__ == "__main__":
    unittest.main()
