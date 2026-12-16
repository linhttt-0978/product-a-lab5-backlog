"""Assign iterations (greedy by epic dependency order, parent groups kept together) and the simulated Sprint 1 statuses."""
import json, pathlib
here = pathlib.Path(__file__).parent
d = json.loads((here / "swp-final.json").read_text(encoding="utf-8"))
key = lambda t: t.split("]")[0][1:]
leaves = {key(i["title"]): i["finalSWP"] for i in d["issues"]}
lam_ro = {key(i["title"]) for i in d["issues"] if i["title"].split("] ", 1)[1].startswith("Làm rõ")}
CAP = 100
ORDER = ["E01", "E02", "E08", "E03", "E04", "E05", "E06", "E07", "E09", "E10"]
sprint_of = {}
for k in leaves:
    if k.startswith("E01") or k in lam_ro:
        sprint_of[k] = 1
groups = {}
for k in sorted(leaves):
    if k in sprint_of: continue
    groups.setdefault(k.split(".")[0], []).append(k)
cur, load = 2, 0
for ep in ORDER[1:]:
    for g in sorted(x for x in groups if x.startswith(ep)):
        s = sum(leaves[k] for k in groups[g])
        if load + s > CAP and load > 0:
            cur, load = cur + 1, 0
        for k in groups[g]: sprint_of[k] = cur
        load += s
STATUS = {  # simulated state at end of Sprint 1 (2027-01-15)
    "Done": ["E01-01", "E01-02.1", "E01-02.2", "E01-02.3", "E01-03.1", "E01-03.2", "E01-04.1", "E01-05.1", "E01-05.2",
             "E01-05.3", "E01-06.1", "E01-07.1", "E02-06", "E02-07", "E04-08", "E05-06", "E07-01.4", "E07-10.3", "E07-12.4"],
    "In Review": ["E01-03.3", "E01-06.2"],
    "In Progress": ["E01-05.4", "E01-07.2", "E01-07.3"],
    "Blocked": ["E01-04.4", "E01-04.2", "E07-10.4", "E09-04.1"],
}
status_of = {k: s for s, ks in STATUS.items() for k in ks}
out = {"sprint_of": sprint_of, "status_of": status_of}
(here / "sprint-plan.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
from collections import Counter
c = Counter(); n = Counter()
for k, s in sprint_of.items(): c[s] += leaves[k]; n[s] += 1
print({f"S{k}": (n[k], c[k]) for k in sorted(c)})
s1 = [k for k in sprint_of if sprint_of[k] == 1]
sc = Counter(); sn = Counter()
for k in s1: st = status_of.get(k, "Todo"); sc[st] += leaves[k]; sn[st] += 1
print({k: (sn[k], sc[k]) for k in sc})
