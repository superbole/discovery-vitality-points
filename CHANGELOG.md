# Changelog — Discovery Vitality Points

Newest first.

## 2026-08-25 — Claude Code automation pass

Ran the automation recommender and implemented the cheap, local pieces:

- **Accepted — PostToolUse hook** (`.claude/hooks/compile_check.py`): after
  editing a `source/*.mc` file, runs a quick `monkeyc` compile against
  edge840 and reports errors. Matches CLAUDE.md's "compile frequently" rule.
  Spawns monkeyc with `CREATE_NO_WINDOW` so it never flashes a console.
- **Accepted — PreToolUse hook** (`.claude/hooks/guard_protected_files.py`):
  blocks Edit/Write on the signing key (`developer_key.der`, `*.der/.key/.pem`)
  and on `docs/design-spec.md`, enforcing AGENTS.md's existing
  do-not-modify-without-review note instead of leaving it as a comment.
- **Accepted — skill** (`.claude/skills/build-all-devices/SKILL.md`): builds
  all four supported devices (edge840, edge530, fr745, fenix5xplus) in one
  pass and reports pass/fail, since `build.ps1` only does one device at a
  time.
- **Refused — MCP servers** (context7, GitHub, etc.): no external API or
  library-doc surface this project actually needs beyond the Garmin SDK
  docs (already reachable via WebFetch); `gh` CLI already covers repo work.
- **Refused — subagents** (code-reviewer, security-reviewer, etc.): codebase
  is 4 source files; parallel-review tooling is overhead, not value, at this
  size.
- **Refused — SessionStart hook / always-loaded file**: that slot belongs to
  the workspace-wide re-entry system (NEXT.md/CHANGELOG.md), not a
  project-specific automation.
