"""Tiny i18n layer: source strings are English, translations live in per-language dicts.

Language resolution: --lang flag > WSLDU_LANG > LC_ALL > LC_MESSAGES > LANG.
When the Linux locale is C/POSIX (the WSL default), the Windows display language is used.
"""
import os
import subprocess

from .lang_fr import FR

SUPPORTED = ("en", "fr")
TABLES = {"fr": FR}
LANG = "en"


def _windows_lang():
    try:
        out = subprocess.run(
            ["reg.exe", "query", r"HKCU\Control Panel\International", "/v", "LocaleName"],
            capture_output=True, timeout=3).stdout.decode("ascii", "ignore")
    except (OSError, subprocess.SubprocessError):
        return None
    for line in out.splitlines():
        if "LocaleName" in line:
            return line.split()[-1]
    return None


def detect(explicit=None):
    """Pick the UI language and store it in LANG."""
    global LANG
    value = explicit or os.environ.get("WSLDU_LANG")
    if not value:
        for var in ("LC_ALL", "LC_MESSAGES", "LANG"):
            v = os.environ.get(var)
            if v:
                value = v
                break
    if not value or value.split(".")[0] in ("C", "POSIX"):
        value = _windows_lang() or value or "en"
    set_lang(value)
    return LANG


def set_lang(value):
    global LANG
    value = (value or "en").lower()
    LANG = next((code for code in SUPPORTED if value.startswith(code)), "en")


def _(text, **kw):
    """Translate an English source string, then apply str.format(**kw)."""
    table = TABLES.get(LANG)
    if table:
        text = table.get(text, text)
    return text.format(**kw) if kw else text


def table():
    """Translation table of the current language (sent to the web UI)."""
    return TABLES.get(LANG, {})
