"""List translatable strings missing from a language table (used by the tests and by translators).

    python3 tools/i18n_check.py          # prints missing French strings
"""
import ast
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def py_strings():
    found = set()
    pkg = os.path.join(ROOT, "wsldu")
    for name in os.listdir(pkg):
        if not name.endswith(".py") or name.startswith("lang_"):
            continue
        tree = ast.parse(read(os.path.join(pkg, name)))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "_" and node.args \
                    and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                found.add(node.args[0].value)
    from wsldu import core, tui
    found.update(_ for _ in tui.TABS)
    found.update(tui.HELP.values())
    found.update(core.DOCKER_KINDS.values())
    found.update(("Images", "Containers", "Local Volumes", "Build Cache"))
    from wsldu.core import Docker
    d = Docker()
    d.available, d.error = True, ""
    for it in core.cleanup_items(d) + _all_cleanup_labels():
        found.add(it["label"])
        if it.get("warn"):
            found.add(it["warn"])
    return found


def _all_cleanup_labels():
    """cleanup_items only lists what exists on this machine: read every label from the source."""
    src = read(os.path.join(ROOT, "wsldu", "core.py"))
    start, end = src.index("def cleanup_items"), src.index("def measure_cleanup")
    tree = ast.parse(src[start:end])
    out = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Tuple) and node.elts and isinstance(node.elts[0], ast.Constant) \
                and isinstance(node.elts[0].value, str):
            vals = [e.value for e in node.elts if isinstance(e, ast.Constant) and isinstance(e.value, str)]
            out.append(dict(label=vals[0], warn=vals[-1] if len(node.elts) >= 4 else ""))
        if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "dict":
            kw = {k.arg: k.value.value for k in node.keywords if isinstance(k.value, ast.Constant)}
            if "label" in kw:
                out.append(dict(label=kw["label"], warn=kw.get("warn", "")))
    return [o for o in out if not o["label"].startswith(("~/", "/", "rm ", "find "))
            or o["label"] in ("/tmp (files not accessed for 7 days)", "/var/tmp (files older than 7 days)",
                              "~/.cache (total)")]


def js_strings():
    html = read(os.path.join(ROOT, "wsldu", "static", "index.html"))
    found = set(re.findall(r'\bt\("((?:[^"\\]|\\.)*)"', html))
    found.update(re.findall(r'\["\w+", "([^"]+)"\]', html))        # TABS
    found.update(re.findall(r'"build-cache": "([^"]+)"', html))
    return {s.encode().decode("unicode_escape").encode("latin-1").decode("utf-8") for s in found}


def all_strings():
    return {s for s in py_strings() | js_strings() if s.strip()}


if __name__ == "__main__":
    from wsldu.lang_fr import FR
    missing = sorted(all_strings() - set(FR))
    for s in missing:
        print(repr(s))
    extra = sorted(set(FR) - all_strings())
    if extra:
        print("\n# unused:", *map(repr, extra), sep="\n")
    sys.exit(1 if missing else 0)
