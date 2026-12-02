"""Build dist/wsldu.pyz: a single-file, dependency-free executable (needs python3 >= 3.8).

    python3 tools/build_pyz.py        # -> dist/wsldu.pyz and dist/wsldu.pyz.sha256
"""
import hashlib
import os
import shutil
import sys
import tempfile
import zipapp

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def build(out_dir=None):
    out_dir = out_dir or os.path.join(ROOT, "dist")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "wsldu.pyz")
    with tempfile.TemporaryDirectory() as tmp:
        shutil.copytree(os.path.join(ROOT, "wsldu"), os.path.join(tmp, "wsldu"),
                        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        with open(os.path.join(tmp, "__main__.py"), "w") as f:
            f.write("from wsldu.cli import main\n\nmain()\n")
        zipapp.create_archive(tmp, target, interpreter="/usr/bin/env python3", compressed=True)
    with open(target, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    with open(target + ".sha256", "w") as f:
        f.write(f"{digest}  wsldu.pyz\n")
    return target


if __name__ == "__main__":
    path = build(*sys.argv[1:])
    print(f"{path} ({os.path.getsize(path) // 1024} KB)")
