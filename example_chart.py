import matplotlib.pyplot as plt
from collections import Counter
import matplotlib
matplotlib.use("TkAgg")   # or "Qt5Agg" if you have PyQt5/PySide2
import matplotlib.pyplot as plt

# pretend these came from your analyzer
findings = [
    {"rule_id": "UA001", "message": "Derived state misuse"},
    {"rule_id": "UA001", "message": "Derived state misuse"},
    {"rule_id": "UA002", "message": "Stale closure"},
]

def plot_findings(findings):
    ## what does this return

    # counts = Counter(f["rule_id"] for f in findings)
    counts = Counter(f["message"] for f in findings)
    rules = list(counts.keys())
    values = list(counts.values())

    ### default
    colors = plt.cm.tab10.colors[:len(rules)]

    # Use ColorBrewer Set2 qualitative palette
    colors = plt.cm.Set2.colors[:len(rules)]

    plt.bar(rules, values, color=colors)
    #plt.bar(rules, values)
    plt.xlabel("Rule")
    plt.ylabel("Violations")
    plt.title("Code Quality Findings")
    plt.show()

plot_findings(findings)
