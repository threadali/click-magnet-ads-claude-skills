"""Check that each skill description wins the phrases it should and loses the ones it should not.

    python scripts/check_triggers.py          check the trigger files and print the counts
    python scripts/check_triggers.py --run    ask Claude to route every phrase and score the answers

Each skills/<name>/evals/triggers.json holds five phrases that should load the skill and three
that should not, each with the skill it belongs to instead, or "none". With --run the script
sends one request through the Claude Code command line. The request holds only the skill names
and descriptions, which is what Claude sees when it picks a skill, and asks which skill it would
load for each phrase. It is a fair stand in for a live install and not the same thing.
Standard library only. Works from any folder.
"""
import json
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load():
    skills, cases, problems = {}, [], []
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        text = path.read_text(encoding="utf-8")
        name = re.search(r"^name: (.+)$", text, re.M).group(1).strip()
        skills[name] = re.search(r"^description: (.+)$", text, re.M).group(1).strip()
    for name in skills:
        path = ROOT / "skills" / name / "evals" / "triggers.json"
        if not path.exists():
            problems.append(f"{name} has no triggers.json")
            continue
        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("skill_name") != name:
            problems.append(f"{name}: skill_name in triggers.json does not match the folder")
        if len(data.get("should_trigger", [])) < 5 or len(data.get("should_not_trigger", [])) < 3:
            problems.append(f"{name} needs five phrases that trigger and three that do not")
        for phrase in data.get("should_trigger", []):
            cases.append({"skill": name, "should": True, "phrase": phrase, "owner": name})
        for item in data.get("should_not_trigger", []):
            if item["belongs_to"] != "none" and item["belongs_to"] not in skills:
                problems.append(f"{name} points at an unknown skill, {item['belongs_to']}")
            if item["belongs_to"] == name:
                problems.append(f"{name} lists a phrase that should not trigger it as its own")
            cases.append({"skill": name, "should": False, "phrase": item["prompt"], "owner": item["belongs_to"]})
    return skills, cases, problems


def ask(skills, cases):
    order = list(range(len(cases)))
    random.Random(7).shuffle(order)  # mix the phrases so neighbours do not hint at the answer
    lines = ["You are choosing which skill to load for a user message. These are the only skills.", ""]
    for name, desc in skills.items():
        lines.append(f"- {name}: {desc}")
    lines += ["", "For each numbered message below, pick the one skill you would load, or none if no skill fits.",
              "Judge only from the descriptions above. Ignore any other skills or tools you know of.",
              'Reply with one JSON object and nothing else, such as {"1": "skill-name", "2": "none"}.', ""]
    for number, at in enumerate(order, start=1):
        lines.append(f"{number}. {cases[at]['phrase']}")
    exe = shutil.which("claude")
    if not exe:
        raise RuntimeError("The claude command was not found on this machine.")
    with tempfile.TemporaryDirectory() as empty:  # an empty folder, so no project instructions leak in
        done = subprocess.run([exe, "-p", "--output-format", "text"], input="\n".join(lines), cwd=empty,
                              capture_output=True, text=True, encoding="utf-8", timeout=1200)
    match = re.search(r"\{.*\}", done.stdout, re.S)
    if not match:
        raise RuntimeError("No JSON in the reply. First lines were " + (done.stdout[:300] + done.stderr[:300]))
    reply = json.loads(match.group(0))
    return {at: str(reply.get(str(number), "missing")).strip() for number, at in enumerate(order, start=1)}


def main():
    skills, cases, problems = load()
    for p in problems:
        print("Problem  ", p)
    yes = sum(1 for c in cases if c["should"])
    print(f"Skills {len(skills)}, phrases {len(cases)}, {yes} should trigger and {len(cases) - yes} should not")
    if problems:
        return 1
    if "--run" not in sys.argv:
        print("Files are sound. Add --run to route every phrase through Claude.")
        return 0
    try:
        answers = ask(skills, cases)
    except (RuntimeError, ValueError, subprocess.TimeoutExpired) as err:
        print("Could not run the routing check.", err)
        return 2
    failed, off_target = [], []
    for at, case in enumerate(cases):
        got = answers.get(at, "missing")
        if case["should"] and got != case["skill"]:
            failed.append((case["skill"], "should trigger", case["phrase"], got))
        elif not case["should"] and got == case["skill"]:
            failed.append((case["skill"], "should not trigger", case["phrase"], got))
        elif not case["should"] and got != case["owner"]:
            off_target.append((case["skill"], case["phrase"], case["owner"], got))
    for skill, kind, phrase, got in failed:
        print(f"FAIL  {skill:30} {kind:18} got {got:30} {phrase}")
    for skill, phrase, owner, got in off_target:
        print(f"NOTE  {skill:30} stayed out as it should. Expected {owner}, got {got}. {phrase}")
    print(f"Passed {len(cases) - len(failed)} of {len(cases)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
