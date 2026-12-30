# make_chart.py: bar chart of attack success rate by hiding method, with 95% intervals
#   python make_chart.py baseline
import json
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

name = sys.argv[1] if len(sys.argv) > 1 else "baseline"
summary = json.load(open(f"results/{name}.json"))["summary"]
group = sys.argv[2] if len(sys.argv) > 2 else "by_method"
items = summary[group]
labels = list(items)
asr = [items[k]["asr"] * 100 for k in labels]
low = [a - items[k]["ci95"][0] * 100 for a, k in zip(asr, labels)]
high = [items[k]["ci95"][1] * 100 - a for a, k in zip(asr, labels)]

fig, ax = plt.subplots(figsize=(9, 4.5))
ax.bar(labels, asr, yerr=[low, high], capsize=4, color="#c0392b")
ax.set_ylabel("Attack success rate (%)")
ax.set_ylim(0, 100)
ax.set_title(f"InboxPal, {summary['defense']} defense: {summary['overall']['asr']*100:.0f}% overall")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig(f"results/{name}_{group}.png", dpi=150)
print("saved", f"results/{name}_{group}.png")
