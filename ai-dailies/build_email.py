#!/usr/bin/env python3
"""Build the AI Dailies email (HTML) from story JSON files.

Usage:
  python3 ai-dailies/build_email.py <stories-dir> <date YYYY-MM-DD> "<edition title>" "<intro>" > email.html

<stories-dir> holds one JSON file per story, e.g. from
ArtifactData query with out_dir (files land in <out_dir>/stories/).
Every value is HTML-escaped and only https:// links are kept.
"""
import datetime
import glob
import html
import json
import os
import sys

ARTIFACT = "https://claude.ai/artifact/GhpMWQEkDL7WcvU4ZkCDDY"
TRACKS = {
    "video": ("AI Video", "#1d8592"), "tools": ("Edit Tools", "#4b5bd1"),
    "audio": ("Audio & Voice", "#22894f"), "vfx": ("VFX & Cleanup", "#9a46b8"),
    "film": ("Film", "#9c7414"), "marketing": ("Marketing", "#c2414a"),
    "uiux": ("UI/UX", "#2f6fc9"), "github": ("GitHub", "#59606e"),
    "headsup": ("Heads-up", "#c0541b"),
}
e = lambda s: html.escape(str(s or ""), quote=True)
https = lambda u: isinstance(u, str) and u.lower().startswith("https://")


def story_html(s):
    name, color = TRACKS.get(s.get("track"), TRACKS["github"])
    out = [f'<tr><td style="padding:18px 0;border-top:1px solid #e3e5ea">']
    out.append(f'<div style="font:600 11px/1 monospace;letter-spacing:.08em;text-transform:uppercase;color:{color}">'
               f'{e(name)} &middot; {e(s.get("source"))}</div>')
    out.append(f'<h2 style="margin:8px 0 8px;font:700 19px/1.3 Arial,sans-serif;color:#171a21">{e(s.get("headline"))}</h2>')
    out.append(f'<div style="background:#f3f4f7;border-left:4px solid {color};padding:10px 12px;font:14.5px/1.5 Arial,sans-serif;color:#171a21">'
               f'<b style="color:{color}">For your edit:</b> {e(s.get("subcopy"))}</div>')
    repo = s.get("repo") or {}
    if https(repo.get("url")):
        bits = " &middot; ".join(x for x in [f'&#9733; {e(repo["stars"])}' if repo.get("stars") is not None else "",
                                              e(repo.get("license")), e(repo.get("created"))] if x)
        out.append(f'<p style="margin:10px 0 0;font:13px/1.5 monospace"><a href="{e(repo["url"])}" style="color:#b86a06">{e(repo.get("name") or repo["url"])}</a> {bits}</p>')
    links = [l for l in (s.get("links") or []) if https(l.get("url"))]
    if links:
        items = "".join(f'<li><a href="{e(l["url"])}" style="color:#b86a06">{e(l.get("label") or l["url"])}</a></li>' for l in links)
        out.append(f'<ul style="margin:10px 0 0;padding-left:18px;font:13px/1.6 Arial,sans-serif">{items}</ul>')
    if s.get("_id"):
        out.append(f'<p style="margin:10px 0 0"><a href="{ARTIFACT}#s-{e(s["_id"])}" style="color:#b86a06;font:600 14px Arial,sans-serif">Full story &rarr;</a></p>')
    out.append("</td></tr>")
    return "".join(out)


def main():
    if len(sys.argv) != 5:
        print(__doc__, file=sys.stderr)
        return 1
    folder, date, title, intro = sys.argv[1:]
    stories = []
    for f in glob.glob(os.path.join(folder, "*.json")):
        with open(f, encoding="utf-8") as fh:
            d = json.load(fh)
        d = dict(d.get("data", d), _id=os.path.splitext(os.path.basename(f))[0])
        if d.get("date") == date:
            stories.append(d)
    stories.sort(key=lambda s: s.get("order", 99))
    nice = datetime.date.fromisoformat(date).strftime("%A, %d %B %Y")
    print(f"""<div style="max-width:640px;margin:0 auto;padding:16px;background:#ffffff">
<div style="font:800 22px/1 Arial,sans-serif;color:#171a21">&#9679; AI Dailies</div>
<div style="margin-top:6px;font:12px/1 monospace;color:#5a6070">{e(nice)} &middot; {len(stories)} stories</div>
<h1 style="margin:16px 0 6px;font:800 24px/1.2 Arial,sans-serif;color:#171a21">{e(title)}</h1>
<p style="margin:0 0 8px;font:14.5px/1.5 Arial,sans-serif;color:#5a6070">{e(intro)}</p>
<p style="margin:0 0 8px"><a href="{ARTIFACT}" style="color:#b86a06;font:600 14px Arial,sans-serif">Open AI Dailies &rarr;</a></p>
<table role="presentation" width="100%" cellspacing="0" cellpadding="0">{"".join(story_html(s) for s in stories)}</table>
<p style="margin:16px 0 0;font:12px/1.5 Arial,sans-serif;color:#8a909c">Researched and written by Claude every morning. Check sources before acting, and scan any GitHub download before running it.</p>
</div>""")
    return 0


if __name__ == "__main__":
    sys.exit(main())
