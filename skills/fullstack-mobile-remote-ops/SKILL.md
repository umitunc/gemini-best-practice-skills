---
name: fullstack-mobile-remote-ops
version: "1.0.0"
description: >-
  Build, debug, verify, and deploy polyglot full-stack web apps (Laravel/PHP,
  Rust, TypeScript/Node/React), cross-platform mobile apps (Flutter/Dart MCP,
  Android Kotlin/Gradle, Compose Preview, ADB hardware testing), and Linux/SSH
  production deployments safely.
---

# Full-Stack, Mobile & Safe Remote Server Operations

Apply these battle-tested operational protocols across backend APIs, cross-platform mobile devices, and remote Linux production hosts.

## 1. Backend & Polyglot API Discipline (Laravel, Rust, Node/TS, Python)

- **Transactional Integrity:** Wrap multi-table writes in explicit database transactions (`DB::transaction`, `sqlx` tx) with idempotency keys on payment, task, or webhook endpoints.
- **Schema & Encoding Safety:** Serialize JSON responses and config manifests strictly as **UTF-8 without BOM** (`EF BB BF` breaks mobile OkHttp, Rust `serde_json`, and Linux parsers). Note Windows PowerShell 5.1 `Set-Content -Encoding UTF8` writes a BOM by default — always write UTF-8 without BOM via native file tools or Python `Path.write_bytes(text.encode("utf-8"))`.
- **Hybrid Polyglot Bridges (e.g., Laravel + Rust):** Keep Laravel focused on auth, tenancy, billing, and business orchestration while delegating CPU-bound parsing, crypto, real-time indexing, or media pipelines to Rust over typed HTTP/gRPC, Redis streams, or CLI workers with strict timeouts.

## 2. Mobile & On-Device Hardware Verification (Flutter, Android CLI & ADB)

Never rely on "it compiles" for mobile or tablet software:
1. **Live Static & Runtime Inspection:** Use `dart-mcp-server` (`analyze_files`, `get_runtime_errors`, `widget_inspector`, `hot_reload`) for Flutter/Dart, and `compose-preview` (`android preview render`) for Jetpack Compose UI changes.
2. **Physical / Virtual Device Loop (`android-device-hub` & `adb`):**
   - Force-stop and relaunch after binary/plugin swaps so new `.dex` / native bundles load cleanly.
   - Capture live evidence: `adb shell screencap -p /sdcard/verify.png` -> `adb pull` -> inspect visually with `read_file`.
   - Filter process-scoped logs (`logcat -d --pid=<PID>`) for image loader errors, network TLS/DNS failures, and main-thread jank before marking done.

## 3. Safe Remote Linux / SSH Deployment Runbook

1. **Pre-Deploy Preflight:** Confirm user approval before mutating production state; inspect target path, ownership (`chown`), and existing version/slug collisions first.
2. **Binary-Safe Transport:** When Windows `scp` or PowerShell quoting mangles payloads or SFTP subsystems drop connections, stream Base64 or raw stdin over `ssh` via Python `subprocess.run(["ssh", host, "cat > /tmp/payload"], input=data, check=True)` and move atomically (`mv`) after checksum verification.
3. **Cache Busting & Rollback Readiness:** Update versioned query params (`?v=<N+1>`), `sha256` file hashes, and file sizes atomically, and verify the live public HTTPS endpoint + health check immediately after deploy.
