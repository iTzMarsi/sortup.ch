#!/usr/bin/env python3
"""Zahlen der App (Limits, XP, Wochenziele, Grenzen) aus dem App-Repo lesen und in
tools/app_constants.json schreiben. Die Anleitung setzt sie beim Build über {{name}} ein,
damit Website und App nicht auseinanderlaufen.

    python3 tools/sync_app_constants.py ../yugioh-card-scanner-mobile
    python3 tools/build_site.py

Findet das Skript einen Wert nicht mehr (Code umgebaut), bricht es ab, statt einen alten Wert stehen zu lassen.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "tools" / "app_constants.json"


def num(v):
    f = float(v)
    return int(f) if f.is_integer() else f


def chf(v):
    return f"{float(v):.2f}"


def main(app):
    lib = Path(app) / "lib"
    src = {p: (lib / p).read_text(encoding="utf-8") for p in
           ["app_config.dart", "core/progress.dart", "core/settings.dart", "core/session.dart"]}
    cfg, prog, sett = src["app_config.dart"], src["core/progress.dart"], src["core/settings.dart"]

    def grab(text, pattern, name):
        m = re.search(pattern, text, re.S)
        if not m:
            sys.exit(f"nicht gefunden: {name} ({pattern})")
        return m.group(1)

    goals = re.findall(r"\((\d+), tr\('[^']+'\), tr\('[^']+'\)\)", grab(prog, r"weeklyGoalOptions => .*?\[(.*?)\];", "weeklyGoalOptions"))
    xp = re.search(r"Tier\.red => (\d+),\s*Tier\.yellow => (\d+),\s*Tier\.green => (\d+),", prog)
    bonus = re.search(r"\(highValue \? (\d+) : 0\) \+ \(combo >= (\d+) \? (\d+) : 0\)", prog)
    if not (goals and xp and bonus):
        sys.exit("XP oder Wochenziele nicht gefunden")

    c = {
        "free_scans": num(grab(cfg, r"freeScansPerWeek = (\d+);", "freeScansPerWeek")),
        "free_sessions": num(grab(cfg, r"freeSessions = (\d+);", "freeSessions")),
        "offline_days": num(grab(cfg, r"offlineGrace = Duration\(days: (\d+)\)", "offlineGrace")),
        "goal_1": num(goals[0]), "goal_2": num(goals[1]), "goal_3": num(goals[2]), "goal_4": num(goals[3]),
        "goal_default": num(grab(prog, r"defaultWeeklyGoal = (\d+);", "defaultWeeklyGoal")),
        "xp_bulk": num(xp.group(1)), "xp_lot": num(xp.group(2)), "xp_single": num(xp.group(3)),
        "xp_bonus": num(bonus.group(1)), "combo_from": num(bonus.group(2)), "xp_combo": num(bonus.group(3)),
        "xp_bonus_chf": chf(grab(prog, r"xpBonusFromChf = ([\d.]+);", "xpBonusFromChf")),
        "combo_gap_s": num(grab(prog, r"comboGap = Duration\(seconds: (\d+)\)", "comboGap")),
        "badges": len(re.findall(r"^\s*Achievement\('", prog, re.M)),
        "red_below": chf(grab(sett, r"double redBelow = ([\d.]+);", "redBelow")),
        "green_from": chf(grab(sett, r"double greenFrom = ([\d.]+);", "greenFrom")),
        "rarity_diff": chf(grab(sett, r"double rarityPickDiff = ([\d.]+);", "rarityPickDiff")),
        "warn_span": chf(grab(sett, r"double versionWarnSpan = ([\d.]+);", "versionWarnSpan")),
        "buy_single_pct": num(grab(sett, r"double buyPctGreen = ([\d.]+);", "buyPctGreen")),
        "buy_lot_pct": num(grab(sett, r"double buyPctYellow = ([\d.]+);", "buyPctYellow")),
        "buy_bulk_chf": chf(grab(sett, r"double buyBulkPerCard = ([\d.]+);", "buyBulkPerCard")),
    }
    c["lot_to"] = f"{float(c['green_from']) - 0.01:.2f}"
    OUT.write_text(json.dumps(c, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(ROOT)}: {len(c)} Werte")
    for k, v in c.items():
        print(f"  {k} = {v}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
