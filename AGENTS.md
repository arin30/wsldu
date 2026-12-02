# Notes for AI agents

## Using wsldu to help a user free disk space

Follow [`wsldu/skill/SKILL.md`](wsldu/skill/SKILL.md). In short: run
`wsldu --report --json --scan ~`, write `~/wsldu-plan.json`, and let the user review it with
`wsldu --apply ~/wsldu-plan.json` or `wsldu --web --plan ~/wsldu-plan.json`.
Never delete files, prune Docker, apply a plan or compact disks yourself.

## Working on this repository

- Python standard library only, Python >= 3.8. No dependencies, ever.
- Code and comments in English. Every user-facing string goes through `_()` (Python) or `t()`
  (web page) and needs a French translation in `wsldu/lang_fr.py`: `python3 tools/i18n_check.py`.
- Tests: `python3 -m unittest discover -s tests`. Lint: `ruff check .`.
- `wsldu/core.py` holds the logic (scan, Docker, cleanups, Windows side), `tui.py` the curses UI,
  `web.py` + `static/index.html` the web UI, `plan.py` the AI plans, `update.py` self-update.
- Releases: bump `__version__` in `wsldu/__init__.py` + a `CHANGELOG.md` section; CI publishes.
