"""Print the CHANGELOG.md section of a version (release notes)."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
version = sys.argv[1]
with open(os.path.join(ROOT, "CHANGELOG.md"), encoding="utf-8") as f:
    text = f.read()
m = re.search(rf"^## \[?v?{re.escape(version)}\]?.*?$(.*?)(?=^## |\Z)", text, re.M | re.S)
body = m.group(1).strip() if m else "See CHANGELOG.md."
print(body + "\n\n**Install / update**\n\n```sh\ncurl -fsSL https://raw.githubusercontent.com/"
      "koffijoel/wsldu/main/install.sh | sh\n# or, if already installed:\nwsldu --update\n```")
