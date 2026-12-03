#!/usr/bin/env python3
"""Rebuild README.md from prs.json using the GitHub CLI (`gh`) for live PR state."""
import json, subprocess, pathlib

root = pathlib.Path(__file__).resolve().parent.parent
prs = json.loads((root / "prs.json").read_text())

def state(repo, n):
    out = subprocess.run(
        ["gh", "pr", "view", str(n), "--repo", repo, "--json", "state,mergedAt"],
        capture_output=True, text=True)
    if out.returncode:
        return "Unknown"
    d = json.loads(out.stdout)
    return {"MERGED": "Merged", "OPEN": "Open", "CLOSED": "Closed"}.get(d["state"], d["state"])

rows = []
merged = 0
for p in prs:
    s = state(p["repo"], p["pr"])
    merged += s == "Merged"
    name = p["repo"].split("/")[1]
    rows.append(f"| [{name}](https://github.com/{p['repo']}) | {p['what']} | "
                f"[#{p['pr']}](https://github.com/{p['repo']}/pull/{p['pr']}) | {s} |")

readme = f"""# arabize

A list of my contributions that bring open source projects to Arabic: translations, right-to-left (RTL) support, and Arabic docs.

If your project wants an Arabic translation and you are a maintainer, open an issue here or on your own repo and I will have a look.

I use AI tools to help prepare the translations and code. I say so in every pull request. Most translations have not yet been reviewed by other native speakers, so corrections are welcome.

## Contributions

{len(prs)} pull requests, {merged} merged.

| Project | What | PR | Status |
|---|---|---|---|
""" + "\n".join(rows) + "\n"
(root / "README.md").write_text(readme)
print(f"{len(prs)} PRs, {merged} merged")
