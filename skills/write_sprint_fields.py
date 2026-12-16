"""Write Iteration and Status from sprint-plan.json to Project 1. Parents: earliest child sprint; status rolled up from children."""
import json, subprocess, pathlib
PROJECT_ID = "PVT_kwHOBD80s84BwDwu"
ITER_FIELD = "PVTIF_lAHOBD80s84BwDwuzhuBjRo"
ITER = {1: "29805ac0", 2: "ec31cb60", 3: "2e3950c5", 4: "fc0974a4", 5: "6acf52d5", 6: "6ab591c0"}
here = pathlib.Path(__file__).parent
m = json.loads((here / "push-map.json").read_text(encoding="utf-8"))
plan = json.loads((here / "sprint-plan.json").read_text(encoding="utf-8"))
def gql(q, **v):
    a = ["gh", "api", "graphql", "-f", f"query={q}"] + sum([["-f", f"{k}={x}"] for k, x in v.items()], [])
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8")
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)["data"]
st = [n for n in gql('query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{... on ProjectV2SingleSelectField{id name options{id name}}}}}}}', p=PROJECT_ID)["node"]["fields"]["nodes"] if n and n.get("name") == "Status"][0]
opt = {o["name"]: o["id"] for o in st["options"]}
sprint, status = dict(plan["sprint_of"]), dict(plan["status_of"])
for k in m:  # roll up parents (issue level, then epic)
    kids = [c for c in plan["sprint_of"] if c != k and (c.startswith(k + ".") or (len(k) == 3 and c.startswith(k + "-")))]
    if not kids or k in sprint: continue
    ks = [status.get(c, "Todo") for c in kids]
    status[k] = "Done" if all(s == "Done" for s in ks) else "Todo" if all(s == "Todo" for s in ks) else "Blocked" if all(s in ("Blocked", "Todo") for s in ks) and "Blocked" in ks else "In Progress"
    if len(k) > 3: sprint[k] = min(plan["sprint_of"][c] for c in kids)
SEL = 'mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{singleSelectOptionId:$o}}){projectV2Item{id}}}'
IT = 'mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{iterationId:$o}}){projectV2Item{id}}}'
for k, rec in m.items():
    if k in sprint: gql(IT, p=PROJECT_ID, i=rec["item_id"], f=ITER_FIELD, o=ITER[sprint[k]])
    gql(SEL, p=PROJECT_ID, i=rec["item_id"], f=st["id"], o=opt[status.get(k, "Todo")])
(here / "sprint-plan-rollup.json").write_text(json.dumps({"sprint_of": sprint, "status_of": status}, ensure_ascii=False, indent=1), encoding="utf-8")
print("done", len(m))
