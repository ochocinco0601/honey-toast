#!/usr/bin/env python3
"""Build one self-contained page: real screenshots, numbered stamps on what matters, a keyed explanation beside each.

Usage: python -I <this skill folder>/build.py <spec.json> <out.html>
Spec format: SKILL.md beside this file. Callout boxes are in the screenshot's own pixels.
"""
import base64
import html
import json
import sys
from pathlib import Path

CSS = """
:root{--bg:#f6f7f9;--panel:#ffffff;--ink:#1b1f24;--muted:#5a6370;--line:#d5dae1;
--stamp:#d32f2f;--stamp-ink:#ffffff;--hi:rgba(211,47,47,.12);
--display:'Space Grotesk',system-ui,sans-serif;--body:'Inter',system-ui,sans-serif}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#14171b;--panel:#1d2228;--ink:#e8ebef;--muted:#9aa4b1;--line:#343b44;--stamp:#ef4444;--stamp-ink:#ffffff;--hi:rgba(239,68,68,.18);color-scheme:dark}}
:root[data-theme="dark"]{--bg:#14171b;--panel:#1d2228;--ink:#e8ebef;--muted:#9aa4b1;--line:#343b44;--stamp:#ef4444;--stamp-ink:#ffffff;--hi:rgba(239,68,68,.18);color-scheme:dark}
body{background:var(--bg);color:var(--ink);font:15px/1.5 var(--body);margin:0;
padding-block:20px 48px;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.top{display:flex;gap:16px;align-items:baseline;flex-wrap:wrap;max-width:1800px;margin:0 auto}
h1{font:600 22px/1.25 var(--display);margin:0;text-wrap:balance;flex:1}
.ver{font-size:12px;color:var(--muted)}
button.theme{font:13px var(--body);background:var(--panel);color:var(--ink);border:1px solid var(--line);border-radius:6px;padding:4px 10px;cursor:pointer}
ol.key li.ask{display:block;background:none;border:none;padding:0 0 4px;font:600 15px/1.4 var(--display)}
section.shot{max-width:1800px;margin:28px auto 0}
section.shot h2{font:600 17px/1.3 var(--display);margin:0 0 4px}
.src{font-size:12px;color:var(--muted);margin:0 0 10px;word-break:break-all}
.pair{display:flex;flex-wrap:wrap;gap:20px;align-items:flex-start}
.stage{flex:0 1 auto;box-sizing:border-box;max-width:100%;padding:26px}
.frame{position:relative;border:1px solid var(--line);border-radius:4px;background:#fff}
.frame img{display:block;width:100%;height:auto;max-width:100%}
.box{position:absolute;border:2px solid var(--stamp);border-radius:3px}
.stamp.s-left{transform:translate(calc(-100% - 3px),-50%)}
.stamp.s-right{transform:translate(3px,-50%)}
.stamp.s-top{transform:translate(-50%,calc(-100% - 3px))}
.stamp.s-bottom{transform:translate(-50%,3px)}
.stamp{position:absolute;width:20px;height:20px;border-radius:50%;
background:var(--stamp);color:var(--stamp-ink);font:700 12px/20px var(--display);text-align:center;
box-shadow:0 0 0 2px var(--panel);font-variant-numeric:tabular-nums}
ol.key{flex:1 1 300px;min-width:280px;list-style:none;margin:0;padding:26px 0 0;display:grid;gap:5px;align-content:start}
ol.key li{display:grid;grid-template-columns:auto 1fr;gap:8px;background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:4px 10px}
ol.key .n{width:20px;height:20px;border-radius:50%;background:var(--stamp);color:var(--stamp-ink);font:700 12px/20px var(--display);text-align:center}
ol.key b{display:block;font-weight:600;margin-bottom:0}
ol.key p{margin:0;font-size:13px;line-height:1.4}
ol.key li.sub{margin-left:28px}
.stamp,ol.key .n{white-space:nowrap}
.stamp.wide,ol.key .n.wide{width:auto;padding:0 5px;border-radius:10px}
.box.on{background:var(--hi)}
ol.key li.on{background:var(--hi)}
"""

JS = """
document.querySelectorAll('[data-k]').forEach(el=>{
  const k=el.dataset.k;
  const all=()=>document.querySelectorAll('[data-k="'+k+'"]');
  el.addEventListener('mouseenter',()=>all().forEach(e=>e.classList.add('on')));
  el.addEventListener('mouseleave',()=>all().forEach(e=>e.classList.remove('on')));
});
document.getElementById('theme').addEventListener('click',()=>{const r=document.documentElement;const dark=r.dataset.theme?r.dataset.theme==='dark':matchMedia('(prefers-color-scheme: dark)').matches;r.dataset.theme=dark?'light':'dark';});
"""


PAD = 4
MAX_WIDTH = 900
STAMP_SIDES = {"left": (0, 0.5), "right": (1, 0.5), "top": (0.5, 0), "bottom": (0.5, 1)}


def esc(s):
    return html.escape(str(s), quote=True)


def png_size(path):
    b = path.read_bytes()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        sys.exit(f"{path}: only PNG screenshots are supported")
    return int.from_bytes(b[16:20], "big"), int.from_bytes(b[20:24], "big")


def check_shot(shot, w, h, flat):
    labels = [str(c["n"]) for c, _ in flat]
    if len(set(labels)) != len(labels):
        sys.exit(f"{shot['image']}: a stamp number is used twice: {labels}")
    if len(flat) > 6:
        print(f"warning: {shot['image']} has {len(flat)} stamps; past six, crop a second screenshot", file=sys.stderr)
    for c, _ in flat:
        if not (isinstance(c.get("box"), list) and len(c["box"]) == 4 and all(isinstance(v, (int, float)) for v in c["box"])):
            sys.exit(f"{shot['image']}: stamp {c.get('n')} needs a box of four numbers, got {c.get('box')} (a null box means its selector matched nothing)")
        x, y, bw, bh = c["box"]
        if x < 0 or y < 0 or bw <= 0 or bh <= 0 or x + bw > w or y + bh > h:
            sys.exit(f"{shot['image']}: stamp {c['n']} box {c['box']} falls outside the {w}x{h} screenshot")
    for c in shot["callouts"]:
        ax, ay, aw, ah = c["box"]
        for p in c.get("parts", []):
            x, y, bw, bh = p["box"]
            if x < ax or y < ay or x + bw > ax + aw or y + bh > ay + ah:
                sys.exit(f"{shot['image']}: part {p['n']} box {p['box']} is not inside area {c['n']} box {c['box']}")


def render_shot(si, shot, base, scale, question):
    img = (base / shot["image"]).resolve()
    if base.resolve() not in img.parents:
        sys.exit(f"{shot['image']}: the screenshot must sit in the spec's folder or below it")
    w, h = png_size(img)
    flat = []
    for c in shot["callouts"]:
        flat.append((c, False))
        flat += [(p, True) for p in c.get("parts", [])]
    check_shot(shot, w, h, flat)
    boxes, items = [], []
    for c, sub in flat:
        x, y, bw, bh = c["box"]
        x2, y2 = min(w, x + bw + PAD), min(h, y + bh + PAD)
        x, y = max(0, x - PAD), max(0, y - PAD)
        bw, bh = x2 - x, y2 - y
        k = f"{si}-{c['n']}"
        wide = " wide" if len(str(c["n"])) > 1 else ""
        sub_cls = ' class="sub"' if sub else ""
        box_style = f"left:{x / w * 100:.3f}%;top:{y / h * 100:.3f}%;width:{bw / w * 100:.3f}%;height:{bh / h * 100:.3f}%"
        side = c.get("stamp", "left")
        if side not in STAMP_SIDES:
            sys.exit(f"{shot['image']}: stamp {c['n']} has stamp '{side}'; use one of {sorted(STAMP_SIDES)}")
        sx, sy = STAMP_SIDES[side]
        stamp_style = f"left:{(x + sx * bw) / w * 100:.3f}%;top:{(y + sy * bh) / h * 100:.3f}%"
        boxes.append(f'<div class="box" data-k="{k}" style="{box_style}"></div>')
        boxes.append(f'<div class="stamp s-{side}{wide}" data-k="{k}" style="{stamp_style}">{esc(c["n"])}</div>')
        items.append(
            f'<li data-k="{k}"{sub_cls}><span class="n{wide}">{esc(c["n"])}</span>'
            f'<div><b>{esc(c["title"])}</b><p>{esc(c["text"])}</p></div></li>'
        )
    uri = "data:image/png;base64," + base64.b64encode(img.read_bytes()).decode()
    src = f'<p class="src">{esc(shot["source"])}</p>' if shot.get("source") else ""
    return (
        f'<section class="shot"><h2>{esc(shot["heading"])}</h2>{src}'
        f'<div class="pair"><div class="stage" style="width:{min(w / scale, MAX_WIDTH) + 52:.0f}px"><div class="frame">'
        f'<img src="{uri}" alt="{esc(shot.get("alt", shot["heading"]))}" width="{w}" height="{h}">'
        + "".join(boxes)
        + '</div></div><ol class="key">' + (f'<li class="ask">{esc(question)}</li>' if question else '')
        + "".join(items)
        + "</ol></div></section>"
    )


def build(spec_path, out_path):
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    if not spec.get("question"):
        sys.exit("the spec needs a 'question': what the stakeholder should decide or understand from this page")
    parts = [
        "<!-- THIS FILE IS GENERATED. DO NOT EDIT DIRECTLY.\n"
        f"     Source: {spec_path.as_posix()} (and the screenshots it names)\n"
        "     Builder: build.py in the annotated-screenshots skill\n"
        f"     Build: python -I <skill>/build.py {spec_path.as_posix()} <out.html>\n-->",
        "<!doctype html>",
        '<meta charset="utf-8">',
        f"<title>{esc(spec['title'])}</title>",
        '<meta name="claude:viewport-fit-sides" content="cover">',
        f'<meta name="claude:search" content="{esc(spec.get("search", spec["title"]))}">',
        f"<style>{CSS}</style>",
        f'<div class="top"><h1>{esc(spec["title"])}</h1><span class="ver">{esc(spec.get("version", ""))}</span>'
        '<button class="theme" id="theme" type="button">Light / dark</button></div>',
    ]
    parts += [render_shot(si, shot, spec_path.parent, float(spec.get("scale", 1)), shot.get("question", spec["question"] if si == 0 else "")) for si, shot in enumerate(spec["shots"])]
    parts.append(f"<script>{JS}</script>")
    out_path.write_text("\n".join(parts), encoding="utf-8")
    print(f"built {out_path}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(Path(sys.argv[1]), Path(sys.argv[2]))
