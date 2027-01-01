"""Generate the profile table from the COBOL site's published catalog."""

import json
import re
import sys
from pathlib import Path
from html import escape


def render(text, projects):
    before, rest = text.split("## The catalog\n", 1)
    _, after = rest.split("## How it fits together\n", 1)
    lines = [
        "## The catalog",
        "",
        "<!-- Generated from cobolverse.github.io/data/projects.dat via catalog.json -->",
        "| # | Project | What it does | Demo |",
        "|---|---|---|---|",
    ]
    seen = set()
    for i, p in enumerate(projects, 1):
        name, owner = p["repo"], p["owner"]
        if (
            not re.fullmatch(r"[A-Za-z0-9_.-]+", name)
            or owner not in ("cobolverse", "iladin")
            or name in seen
        ):
            raise ValueError(name)
        seen.add(name)
        demo = f"[Open](https://{owner}.github.io/{name}/)" if p.get("site") else ""
        desc = escape(" ".join(p["description"].split())).replace("|", "&#124;")
        lines.append(
            f"| {i} | **[{name}](https://github.com/{owner}/{name})** | {desc} | {demo} |"
        )
    if not seen:
        raise ValueError("Empty catalog")
    return before + "\n".join(lines) + "\n\n## How it fits together\n" + after


if __name__ == "__main__":
    path = Path("profile/README.md")
    doc = json.loads(Path(sys.argv[1]).read_text(encoding="utf8"))
    path.write_bytes(render(path.read_text(encoding="utf8"), doc["projects"]).encode())
