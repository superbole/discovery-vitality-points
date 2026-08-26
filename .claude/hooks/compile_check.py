"""PostToolUse hook: after an Edit/Write to a source/*.mc file, run a quick
monkeyc compile against one reference device (edge840) so a syntax/type
error surfaces immediately instead of at the next manual build.

This matches the existing rule in CLAUDE.md: "Keep changes small; compile
frequently." It only ever reports; it never blocks (exit 0/1, never 2).

Windows note: monkeyc is spawned with CREATE_NO_WINDOW so it never flashes a
console window on every edit.
"""
import json
import os
import subprocess
import sys


def find_sdk_bin():
    env_sdk = os.environ.get("CIQ_SDK_9")
    if env_sdk and os.path.isdir(env_sdk):
        return os.path.join(env_sdk, "bin")
    base = os.path.join(os.environ.get("APPDATA", ""), "Garmin", "ConnectIQ", "Sdks")
    if not os.path.isdir(base):
        return None
    candidates = sorted(
        d for d in os.listdir(base) if d.startswith("connectiq-sdk-win-9.1.0")
    )
    if not candidates:
        return None
    return os.path.join(base, candidates[-1], "bin")


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    tool_input = payload.get("tool_input", {}) or {}
    file_path = (tool_input.get("file_path") or "").replace("\\", "/")
    if not file_path.endswith(".mc"):
        return 0
    if "/source/" not in file_path and not file_path.startswith("source/"):
        return 0

    project_root = payload.get("cwd") or os.getcwd()
    key_path = os.path.join(project_root, "developer_key.der")
    if not os.path.isfile(key_path):
        return 0  # no signing key available in this checkout, skip silently

    sdk_bin = find_sdk_bin()
    if not sdk_bin:
        return 0  # SDK not installed on this machine, skip silently

    monkeyc = os.path.join(sdk_bin, "monkeyc.bat")
    if not os.path.isfile(monkeyc):
        monkeyc = os.path.join(sdk_bin, "monkeyc")
        if not os.path.isfile(monkeyc):
            return 0

    jungle = os.path.join(project_root, "monkey.jungle")
    if not os.path.isfile(jungle):
        return 0

    out_file = os.path.join(project_root, "bin", "_compile_check.prg")

    env = dict(os.environ)
    env["PATH"] = sdk_bin + os.pathsep + env.get("PATH", "")

    creationflags = getattr(subprocess, "CREATE_NO_WINDOW", 0)

    try:
        result = subprocess.run(
            [monkeyc, "-o", out_file, "-f", jungle, "-d", "edge840", "-y", key_path],
            cwd=project_root,
            capture_output=True,
            text=True,
            timeout=90,
            env=env,
            creationflags=creationflags,
        )
    except Exception:
        return 0  # never fail the edit because the check itself misbehaved

    try:
        if os.path.isfile(out_file):
            os.remove(out_file)
    except OSError:
        pass

    if result.returncode != 0:
        sys.stderr.write("Compile check failed (edge840):\n")
        sys.stderr.write(result.stdout or "")
        sys.stderr.write(result.stderr or "")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
