"""PreToolUse hook: block accidental Edit/Write to protected files.

Protects:
  - the Garmin signing key and any key/cert-shaped file (developer_key.der,
    *.der, *.key, *.pem) - already gitignored, but an accidental in-place
    edit or overwrite from a tool call is a separate risk gitignore does not
    cover.
  - docs/design-spec.md - AGENTS.md already states "do not modify without
    review"; this hook enforces that rule instead of leaving it as a comment
    an agent can reason past.

Exit code 2 blocks the tool call and returns the stderr message to Claude.
"""
import json
import re
import sys

PROTECTED_PATTERNS = [
    re.compile(r"(^|/)developer_key\.der$", re.IGNORECASE),
    re.compile(r"\.(der|key|pem)$", re.IGNORECASE),
    re.compile(r"(^|/)docs/design-spec\.md$", re.IGNORECASE),
]


def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    tool_input = payload.get("tool_input", {}) or {}
    file_path = (tool_input.get("file_path") or "").replace("\\", "/")
    if not file_path:
        return 0

    for pat in PROTECTED_PATTERNS:
        if pat.search(file_path):
            sys.stderr.write(
                "Blocked: '%s' is protected (signing key material, or "
                "docs/design-spec.md which AGENTS.md marks do-not-modify-"
                "without-review). Ask Sheldon before editing it.\n" % file_path
            )
            return 2

    return 0


if __name__ == "__main__":
    sys.exit(main())
