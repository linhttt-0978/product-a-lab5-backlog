"""Push backlog.json to GitHub: epic -> issue -> sub-issue (native sub-issues), add to Project, set Loại / Phụ trách / Status.

Idempotent: push-map.json records key -> {number, node_id, item_id}; existing keys are skipped.
Usage: python push_backlog.py backlog.json
"""
import json, subprocess, sys, time, pathlib

OWNER, REPO, PROJECT_ID = "linhttt-0978", "product-a-lab5-backlog", "PVT_kwHOBD80s84BwDwu"
R = f"{OWNER}/{REPO}"
MAP = pathlib.Path(__file__).with_name("push-map.json")


def gh(*args, inp=None):
    r = subprocess.run(["gh", *args], input=inp, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args[:3])}: {r.stderr.strip()}")
    return r.stdout


def gql(query, **vars):
    args = ["api", "graphql", "-f", f"query={query}"]
    for k, v in vars.items():
        args += ["-f", f"{k}={v}"]
    return json.loads(gh(*args))["data"]


def fields():
    q = """query($p:ID!){node(id:$p){... on ProjectV2{fields(first:50){nodes{
      ... on ProjectV2FieldCommon{id name} ... on ProjectV2SingleSelectField{options{id name}}}}}}}"""
    out = {}
    for f in gql(q, p=PROJECT_ID)["node"]["fields"]["nodes"]:
        out[f["name"]] = {"id": f["id"], "opts": {o["name"]: o["id"] for o in f.get("options", [])}}
    return out


F = fields()
EXISTING = {}
for _it in json.loads(gh("issue", "list", "-R", R, "--state", "all", "--limit", "1000", "--json", "number,title")):
    if _it["title"].startswith("["):
        EXISTING[_it["title"].split("]")[0] + "]"] = _it["number"]


def set_select(item, field, option):
    f = F[field]
    gql("""mutation($p:ID!,$i:ID!,$f:ID!,$o:String!){updateProjectV2ItemFieldValue(input:{projectId:$p,itemId:$i,fieldId:$f,
        value:{singleSelectOptionId:$o}}){projectV2Item{id}}}""", p=PROJECT_ID, i=item, f=f["id"], o=f["opts"][option])


OWNER_ROTATION = {"BE": ["BE-1", "BE-2"], "FE": ["FE-1", "FE-2"], "FS": ["BE-1"], "QA": ["QA-1"], "DevOps": ["DevOps-1"]}
counter = {}


def assignee(node):
    if node["title"].startswith("Làm rõ"):
        return "PL"
    role = node.get("role") or "BE"
    pool = OWNER_ROTATION[role]
    counter[role] = counter.get(role, -1) + 1
    return pool[counter[role] % len(pool)]


def body_of(node, kind, parent_key):
    rows = [f"| Mã | `{node['key']}` |", f"| Loại | {kind} |"]
    if parent_key:
        rows.append(f"| Thuộc | `{parent_key}` |")
    if node.get("spec_refs"):
        rows.append(f"| Spec LAB-4 | {node['spec_refs']} |")
    if node.get("role"):
        rows.append(f"| Vai trò | {node['role']} |")
    if node.get("prototype"):
        rows.append(f"| So với prototype LAB-2 | {node['prototype']} |")
    if node.get("depends_on"):
        rows.append(f"| Phụ thuộc | {', '.join('`'+d+'`' for d in node['depends_on'])} |")
    if node.get("constraint"):
        rows.append(f"| Ràng buộc đặc thù | {node['constraint']} |")
    head = "| | |\n|---|---|\n" + "\n".join(rows)
    return f"{head}\n\n{node.get('body','')}\n\n---\n_Spec đầy đủ: bộ thiết kế LAB-4 (BM-2-901). Ước lượng SWP / giờ nằm ở field của Project._"


def labels_of(node, kind, epic):
    ls = []
    if kind == "Epic":
        ls.append("epic")
    if node.get("role"):
        ls.append(f"role:{node['role']}")
    t = (node.get("type") or "").lower()
    if t in ("feature", "task", "test"):
        ls.append(f"type:{t}")
    if node["title"].startswith("Làm rõ"):
        ls.append("lam-ro")
    p = (node.get("prototype") or "")
    if p.startswith("MODIFY"):
        ls.append("prototype:modify")
    elif p.startswith("NEW"):
        ls.append("prototype:new")
    if epic["key"] == "E07":
        ls.append("rang-buoc:完納奨励金")
    elif epic["key"] in ("E02", "E06", "E08"):
        ls.append("rang-buoc:nghiep-vu-nhat")
    return ls


def create(node, kind, parent, epic, m):
    key = node["key"]
    if key in m:
        return m[key]
    title = f"[{key}] {node['title']}"
    num = EXISTING.get(f"[{key}]")
    if num is None:
        args = ["issue", "create", "-R", R, "--title", title, "--body-file", "-"]
        for lb in labels_of(node, kind, epic):
            args += ["--label", lb]
        url = gh(*args, inp=body_of(node, kind, parent and parent["key"])).strip()
        num = int(url.rsplit("/", 1)[1])
    info = json.loads(gh("api", f"repos/{R}/issues/{num}"))
    rec = {"number": num, "id": info["id"], "node_id": info["node_id"]}
    subs = json.loads(gh("api", f"repos/{R}/issues/{m[parent['key']]['number']}/sub_issues")) if parent else []
    if parent and all(x["number"] != num for x in subs):
        gh("api", "-X", "POST", f"repos/{R}/issues/{m[parent['key']]['number']}/sub_issues", "-F", f"sub_issue_id={rec['id']}")
    try:
        item = gql("""mutation($p:ID!,$c:ID!){addProjectV2ItemById(input:{projectId:$p,contentId:$c}){item{id}}}""",
                   p=PROJECT_ID, c=rec["node_id"])["addProjectV2ItemById"]["item"]["id"]
    except RuntimeError as err:
        if "already exists" not in str(err):
            raise
        nodes = gql("""query($c:ID!){node(id:$c){... on Issue{projectItems(first:10){nodes{id project{id}}}}}}""",
                    c=rec["node_id"])["node"]["projectItems"]["nodes"]
        item = next(n["id"] for n in nodes if n["project"]["id"] == PROJECT_ID)
    rec["item_id"] = item
    set_select(item, "Loại", kind)
    set_select(item, "Status", "Todo")
    if kind != "Epic":
        rec["owner"] = assignee(node)
        set_select(item, "Phụ trách (giả định)", rec["owner"])
    else:
        set_select(item, "Phụ trách (giả định)", "PL")
    m[key] = rec
    MAP.write_text(json.dumps(m, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{key} -> #{num}", flush=True)
    time.sleep(1.2)  # stay under GitHub's content-creation secondary rate limit
    return rec


def main(path):
    d = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    m = json.loads(MAP.read_text(encoding="utf-8")) if MAP.exists() else {}
    for e in d["epics"]:
        create(e, "Epic", None, e, m)
        for i in e["issues"]:
            create(i, "Issue", e, e, m)
            for c in i.get("children") or []:
                create(c, "Sub-issue", i, e, m)
    print("total", len(m))


if __name__ == "__main__":
    main(sys.argv[1])
