#!/usr/bin/env python3
"""Make a 2027 notebook from assets/planner.html. Standard library only.

python3 make.py --out notebook.html [--name "نورة"] [--color green|navy|burgundy|purple]
                [--hijri on|off] [--data data.json]
data.json (all optional, UTF-8):
{"appts":[{"title":"إطلاق المشروع","date":"2027-03-05"}],
 "habits":["قراءة"],
 "goals":[{"title":"أتعلم التصوير","steps":["أشتري كاميرا"]}]}
"""
import argparse, datetime, hashlib, json, pathlib, sys

AR = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")
COLORS = ("green", "navy", "burgundy", "purple")


def text(v, limit, what):
    if not isinstance(v, str) or not v.strip():
        sys.exit(f"error: {what} must be non-empty text")
    v = " ".join(v.split()).translate(AR)
    if len(v) > limit:
        sys.exit(f"error: {what} is longer than {limit} characters: {v}")
    return v


def load(path):
    try:
        d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"error: cannot read {path}: {e}")
    if not isinstance(d, dict) or set(d) - {"appts", "habits", "goals"}:
        sys.exit("error: data.json may only hold appts, habits, goals")
    out = {"appts": [], "habits": [], "goals": []}
    for a in d.get("appts", []):
        try:
            day = datetime.date.fromisoformat(a["date"])
        except (KeyError, TypeError, ValueError):
            sys.exit(f"error: bad date in {a} (use YYYY-MM-DD)")
        if day.year != 2027:
            sys.exit(f"error: {day} is not in 2027")
        out["appts"].append({"title": text(a.get("title"), 40, "appointment title"), "date": day.isoformat()})
    out["habits"] = [text(h, 30, "habit") for h in d.get("habits", [])]
    for g in d.get("goals", []):
        steps = [text(x, 60, "goal step") for x in g.get("steps", [])]
        if len(steps) > 10:
            sys.exit("error: a goal holds at most 10 steps")
        out["goals"].append({"title": text(g.get("title"), 40, "goal"), "steps": steps})
    if len(out["habits"]) > 8 or len(out["goals"]) > 8:
        sys.exit("error: at most 8 habits and 8 goals")
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True)
    p.add_argument("--name", default="")
    p.add_argument("--color", choices=COLORS)
    p.add_argument("--hijri", "--islamic", dest="hijri", choices=("on", "off"), default="on")
    p.add_argument("--data")
    a = p.parse_args()
    cfg = {"isl": a.hijri == "on"}
    if a.name.strip():
        cfg["name"] = text(a.name, 24, "name")
        cfg["color"] = a.color or "green"
        cfg["key"] = "-" + hashlib.sha256(cfg["name"].encode()).hexdigest()[:8]
    elif a.color:
        cfg["color"] = a.color
    if a.data:
        cfg.update(load(a.data))
    src = pathlib.Path(__file__).resolve().parent.parent / "assets" / "planner.html"
    html = src.read_text(encoding="utf-8")
    slot = "/*CONFIG*/{}/*END*/"
    if html.count(slot) != 1:
        sys.exit("error: assets/planner.html was changed; restore the original")
    js = json.dumps(cfg, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", " ").replace("\u2029", " ")
    pathlib.Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    pathlib.Path(a.out).write_text(html.replace(slot, js), encoding="utf-8")
    print(f"OK {a.out} {json.dumps(cfg, ensure_ascii=False)}")


main()
