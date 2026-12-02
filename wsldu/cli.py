"""Command line entry point."""
import argparse
import json
import locale
import os
import sys

from . import __version__, core, i18n
from .i18n import _


def build_parser():
    p = argparse.ArgumentParser(
        prog="wsldu",
        description=_("Find what fills your WSL disk, clean it up, and give the space back to Windows."),
        epilog=_("Examples:\n"
                 "  wsldu                  terminal UI on /\n"
                 "  sudo wsldu ~           terminal UI on your home, seeing every file\n"
                 "  wsldu --web            same tool in your browser\n"
                 "  wsldu --report         text report (add --json for scripts)\n"
                 "  wsldu --compact        compact the virtual disks (asks for confirmation)\n"
                 "  wsldu --compact --yes  silent compaction\n"
                 "  wsldu --install-task   one UAC prompt now, no prompt ever after\n"
                 "  wsldu --apply plan.json  review what an AI agent proposes to delete\n"
                 "  wsldu --update         update to the latest release"),
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("path", nargs="?", default="/", help=_("folder to analyse (default: /)"))
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--web", action="store_true", help=_("start the local web UI"))
    mode.add_argument("--report", action="store_true", help=_("print a report and exit"))
    mode.add_argument("--compact", action="store_true",
                      help=_("fstrim + compact the WSL / Docker Desktop virtual disks on Windows"))
    mode.add_argument("--install-task", action="store_true",
                      help=_("install the Windows scheduled task used for prompt-free silent compaction"))
    mode.add_argument("--uninstall-task", action="store_true", help=_("remove that scheduled task"))
    mode.add_argument("--apply", metavar="PLAN", help=_("review a cleanup plan (e.g. written by an AI agent) item by item"))
    mode.add_argument("--update", action="store_true", help=_("update wsldu to the latest GitHub release"))
    mode.add_argument("--check-update", action="store_true", help=_("only check whether a new version exists"))
    mode.add_argument("--install-skill", action="store_true",
                      help=_("install the AI agent skill (Claude Code: ~/.claude/skills/wsldu)"))
    p.add_argument("-y", "--yes", action="store_true",
                   help=_("with --compact: silent mode, no confirmation and hidden window"))
    p.add_argument("--disk", action="append", metavar="NAME",
                   help=_("with --compact: only this distro name or .vhdx path (repeatable)"))
    p.add_argument("--json", action="store_true", help=_("with --report: JSON output"))
    p.add_argument("--scan", metavar="PATH", help=_("with --report: also scan PATH (folders, big files, regenerable)"))
    p.add_argument("--plan", metavar="PLAN", help=_("with --web: open a cleanup plan for review"))
    p.add_argument("--host", default="127.0.0.1", help=_("with --web: address to bind (default: 127.0.0.1)"))
    p.add_argument("--port", type=int, default=8765, help=_("with --web: port (default: 8765, 0 = random)"))
    p.add_argument("--no-browser", action="store_true", help=_("with --web: do not open the browser"))
    p.add_argument("--lang", metavar="CODE",
                   help=_("interface language: {codes} (default: auto)", codes=", ".join(i18n.available())))
    p.add_argument("--list-langs", action="store_true", help=_("list the available languages and where to add yours"))
    p.add_argument("-V", "--version", action="version", version=f"wsldu {__version__}")
    return p


def _windows_or_exit():
    if not core.is_wsl():
        sys.exit("wsldu: " + _("this command only works inside WSL."))
    info = core.windows_info()
    if info.get("error"):
        sys.exit("wsldu: " + info["error"])
    return info


def cmd_compact(args):
    info = _windows_or_exit()
    disks = [d for d in info["disks"] if not args.disk or d["name"] in args.disk or d["win"] in args.disk]
    if not disks:
        sys.exit("wsldu: " + _("No virtual disk found."))
    print(_("Virtual disks:"))
    for d in disks:
        print(f"  {core.human(d['size']):>10}  {d['name']:<30} {d['win']}")
    if not args.yes:
        print("\n" + _("WSL (and this terminal) will be stopped during the compaction."))
    print("\n$ fstrim -av", flush=True)
    ok, msg = core.compact(info, paths=[d["win"] for d in disks] if args.disk else None, silent=args.yes)
    print(("" if ok else "wsldu: ") + msg)
    sys.exit(0 if ok else 1)


def install_skill():
    import pkgutil
    text = pkgutil.get_data("wsldu", "skill/SKILL.md")
    dest = os.path.join(core.HOME, ".claude", "skills", "wsldu")
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "SKILL.md"), "wb") as f:
        f.write(text)
    print(_("Skill installed: {path}", path=os.path.join(dest, "SKILL.md")))
    print(_("Other agents (Codex, Gemini, Cursor...): point them to that file or paste it in AGENTS.md."))


def _update_notice():
    from . import update
    latest = update.notice()
    if latest:
        print(update.notice_text(latest), file=sys.stderr)


def main(argv=None):
    try:
        locale.setlocale(locale.LC_ALL, "")
    except locale.Error:
        pass
    pre = argparse.ArgumentParser(add_help=False)
    pre.add_argument("--lang")
    known, _rest = pre.parse_known_args(argv)
    i18n.detect(known.lang)
    args = build_parser().parse_args(argv)

    if args.list_langs:
        for code, name in i18n.available().items():
            print(f"  {code:<8} {name}")
        print("\n" + _("Add or fix a language: copy a file from {src} to {dst}/<code>.json and translate the values.",
                        src="https://github.com/koffijoel/wsldu/tree/main/wsldu/locales", dst=i18n.user_dir()))
        return
    if args.update or args.check_update:
        from . import update
        ok, msg = update.self_update(check_only=args.check_update)
        print(msg)
        sys.exit(0 if ok else 1)
    if args.install_skill:
        return install_skill()
    if args.apply:
        from . import plan
        try:
            plan.apply_cli(args.apply)
        except (OSError, ValueError) as ex:
            sys.exit("wsldu: " + str(ex))
        return
    if args.report:
        data = core.report_data(scan=os.path.abspath(os.path.expanduser(args.scan)) if args.scan else None)
        if args.json:
            print(json.dumps(data, indent=2, ensure_ascii=False, default=str))
        else:
            core.print_report(data)
            _update_notice()
        return
    if args.compact:
        return cmd_compact(args)
    if args.install_task or args.uninstall_task:
        info = _windows_or_exit()
        ok, msg = (core.install_task if args.install_task else core.uninstall_task)(info)
        print(msg)
        sys.exit(0 if ok else 1)

    root = os.path.abspath(os.path.expanduser(args.path))
    if not os.path.isdir(root):
        sys.exit("wsldu: " + _("{path} is not a folder", path=root))
    if args.web:
        from . import web
        if args.plan:
            from . import plan
            try:
                plan.load(args.plan)
            except (OSError, ValueError) as ex:
                sys.exit("wsldu: " + str(ex))
        web.serve(root, host=args.host, port=args.port, browser=not args.no_browser,
                  plan=os.path.abspath(args.plan) if args.plan else None)
        return
    if not sys.stdout.isatty():
        sys.exit("wsldu: " + _("the terminal UI needs a terminal; try --report or --web."))
    from . import tui
    tui.run(root)


if __name__ == "__main__":
    main()
