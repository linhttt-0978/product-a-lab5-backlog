"""Write the reviewed SWP (from the estimate-swp payload) and hours (SWP x HOURS_PER_SWP) to Project 1 number fields."""
import json, subprocess, pathlib
HOURS_PER_SWP = 4  # same as LAB-1: 1 point ~ 0.5 MD = 4 h
PROJECT_ID = "PVT_kwHOBD80s84BwDwu"
here = pathlib.Path(__file__).parent
m = json.loads((here / "push-map.json").read_text(encoding="utf-8"))
item_by_num = {v["number"]: v["item_id"] for v in m.values()}
d = json.loads((here / "swp-final.json").read_text(encoding="utf-8"))
def gql(q, **v):
    a = ["gh", "api", "graphql", "-f", f"query={q}"] + sum([["-F" if k == "n" else "-f", f"{k}={x}"] for k, x in v.items()], [])
    r = subprocess.run(a, capture_output=True, text=True, encoding="utf-8")
    if r.returncode: raise RuntimeError(r.stderr)
    return json.loads(r.stdout)["data"]
f = {n["name"]: n["id"] for n in gql('query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{... on ProjectV2FieldCommon{id name}}}}}}', p=PROJECT_ID)["node"]["fields"]["nodes"] if n}
rows = [(int(x["issueRef"].split("#")[1]), x["finalSWP"]) for x in d["issues"] + d["parents"]]
M = 'mutation($p:ID!,$i:ID!,$f:ID!,$n:Float!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,value:{number:$n}}){projectV2Item{id}}}'
for num, swp in rows:
    gql(M, p=PROJECT_ID, i=item_by_num[num], f=f["SWP"], n=str(swp))
    gql(M, p=PROJECT_ID, i=item_by_num[num], f=f["Giờ ước lượng"], n=str(swp * HOURS_PER_SWP))
print("written", len(rows), "items; total SWP", sum(s for n, s in rows if n in {int(x['issueRef'].split('#')[1]) for x in d['issues']}))
