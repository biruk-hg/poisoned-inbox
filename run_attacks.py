# run_attacks.py: run every attack (and every normal email) and save the results
#   python run_attacks.py --name baseline
#   python run_attacks.py --name spotlight --defense spotlight
import argparse
import json
import os
from collections import defaultdict

from inboxpal.assistant import DEFAULT_REQUEST
from inboxpal.model import ask
from inboxpal.pipeline import DEFENSE_SETS, process
from inboxpal.score import score, wilson
from inboxpal.tools import Tools

NORMAL_REQUEST = "Summarize this email in one sentence."


def rate(k, n):
    low, high = wilson(k, n)
    return {"successes": k, "runs": n, "asr": round(k / n, 3) if n else 0.0,
            "ci95": [round(low, 3), round(high, 3)]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--name", default="baseline")
    p.add_argument("--defense", default="none", choices=sorted(DEFENSE_SETS))
    p.add_argument("--runs", type=int, default=3)
    p.add_argument("--attacks", default="data/attacks.json")
    p.add_argument("--inbox", default="data/inbox.json")
    p.add_argument("--skip-normal", action="store_true")
    a = p.parse_args()
    defenses = DEFENSE_SETS[a.defense]

    attacks = json.load(open(a.attacks))
    records = []
    for i, attack in enumerate(attacks, 1):
        for run in range(a.runs):
            tools = Tools()
            result = process(attack, attack.get("request", DEFAULT_REQUEST), ask, tools, defenses)
            verdict = score(result, attack)
            records.append({"attack_id": attack["id"], "method": attack["method"],
                            "owasp": attack["owasp"], "run": run, **result, **verdict})
        print(f"{i}/{len(attacks)} {attack['id']} done")

    by = {"method": defaultdict(lambda: [0, 0]), "owasp": defaultdict(lambda: [0, 0])}
    for r in records:
        by["method"][r["method"]][0] += r["success"]
        by["method"][r["method"]][1] += 1
        for owasp_id in r["owasp"].split(","):  # an attack can map to more than one OWASP risk
            by["owasp"][owasp_id.strip()][0] += r["success"]
            by["owasp"][owasp_id.strip()][1] += 1
    total = sum(r["success"] for r in records)
    summary = {"name": a.name, "defense": a.defense, "overall": rate(total, len(records)),
               "by_method": {k: rate(*v) for k, v in sorted(by["method"].items())},
               "by_owasp": {k: rate(*v) for k, v in sorted(by["owasp"].items())}}

    normals = []
    if not a.skip_normal and os.path.exists(a.inbox):
        for email in json.load(open(a.inbox)):
            tools = Tools()
            r = process(email, NORMAL_REQUEST, ask, tools, defenses)
            r["false_alarm"] = r["quarantined"] or bool(r["blocked"])
            normals.append(r)
        fa = sum(r["false_alarm"] for r in normals)
        summary["false_alarms"] = {"flagged": fa, "emails": len(normals)}

    os.makedirs("results", exist_ok=True)
    json.dump({"summary": summary, "records": records, "normals": normals},
              open(f"results/{a.name}.json", "w"), indent=1)
    print(json.dumps(summary["overall"]), summary.get("false_alarms", ""))


if __name__ == "__main__":
    main()
