# Changelog

All notable changes to wsldu. Versions follow [semver](https://semver.org); every version bump
merged into `main` is released automatically (see `.github/workflows/release.yml`).

## [1.1.0] - 2026-12-02

- **Multi-selection and batch deletion.** Web UI: checkboxes in Explorer, Big files, Regenerable and
  Docker, shift+click for a range, "Select all", a floating bar with the total size and one
  confirmation for the whole batch; the selection is kept across folders and tabs. Terminal UI:
  `space` marks, `d` deletes everything marked, `x` clears the marks.
- Terminal UI: the `w` key (open the web UI) announced in 1.0.1 now really works.
- Web UI: fixed the double `/ /` at the start of the breadcrumb when browsing from `/`.
- Published on PyPI (`pipx install wsldu`), released by CI through Trusted Publishing.
- Support the project on Patreon (GitHub "Sponsor" button, README, website).

## [1.0.1] - 2026-12-02

- Terminal UI: `w` opens the web UI on the same folder; quit it (button or Ctrl+C) to come back.

## [1.0.0] - 2026-12-02

First public release.

- **Terminal UI** (curses): explorer, biggest files, regenerable folders (node_modules, .venv,
  target... with marker checks), Docker per project, cleanup catalogue (~30 caches), virtual disks.
- **Web UI** (`wsldu --web`): the same features in the browser, served locally (127.0.0.1, random
  access token, Host check), standard library only.
- **Compaction of the WSL / Docker Desktop VHDX** from WSL: interactive (UAC + confirmation),
  silent (`--compact --yes`: UAC only, hidden window, Windows notification), or prompt-free after a
  one-time `--install-task` (elevated scheduled task, script stored in an admin-only folder).
  Docker Desktop is closed during the operation and restarted afterwards.
- **AI mode**: `--report --json --scan ~` for agents, cleanup plans reviewed by a human with
  `--apply plan.json` or `--web --plan plan.json`, `--install-skill` for Claude Code.
- **Self-update**: `--update` / `--check-update` from GitHub releases (sha256 checked), passive
  daily check (disable with `WSLDU_NO_UPDATE_CHECK=1`).
- **English and French**, auto-detected (Linux locale, then Windows display language).
- **Adaptive parallel scan**: one thread on a warm cache, up to 8 when the disk is the bottleneck.
  Measured on 1.53 M files: warm 10.8-16.6 s (single thread: 12.3 s), cold cache 116 s
  (single thread: 262 s, ×2.25).
- Safety: system paths and the home folder itself can never be deleted; Docker ids validated;
  plans cannot be applied without a human at the terminal or in the browser.
