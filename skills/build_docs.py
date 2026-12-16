"""Generate the data tables of the LAB-5 submission (task-breakdown, estimate, progress-report parts and burndown.svg)
from backlog.json, push-map.json, swp-final.json and sprint-plan-rollup.json, so the docs match the Project exactly.
Prose sections live in the *.tpl.md templates; this script fills {{placeholders}}."""
import json, pathlib, re, collections

W = pathlib.Path(__file__).parent
REPO = W.parent / "repo"
HOURS_PER_SWP = 4
b = json.loads((W / "backlog.json").read_text(encoding="utf-8"))
m = json.loads((W / "push-map.json").read_text(encoding="utf-8"))
swp = json.loads((W / "swp-final.json").read_text(encoding="utf-8"))
plan = json.loads((W / "sprint-plan-rollup.json").read_text(encoding="utf-8"))
num = lambda k: m[k]["number"]
ref = lambda k: f"#{num(k)}"
key_of = lambda t: t.split("]")[0][1:]
leaf_swp = {key_of(i["title"]): i["finalSWP"] for i in swp["issues"]}
all_swp = {key_of(i["title"]): i["finalSWP"] for i in swp["issues"] + swp["parents"]}
nodes = {}
for e in b["epics"]:
    nodes[e["key"]] = e
    for i in e["issues"]:
        nodes[i["key"]] = i
        for c in i.get("children") or []:
            nodes[c["key"]] = c
esc = lambda s: str(s).replace("|", "\\|").replace("\n", " ")

# ---------- Spec -> issue ----------
SPECS = [
    ("PA_SYSTEM_DESIGN", ["PA_SYSTEM_DESIGN"], "DR / diễn tập restore PITR, giám sát ngoài health (N9), EV6 kho lạnh, test tương thích trình duyệt và security test (N11, N12): việc vận hành / kế hoạch test riêng, không có Done khi trong spec."),
    ("api-conventions + error-codes", ["api-conventions", "error-codes"], "—"),
    ("api-list (57 API ID)", ["api-list", "API_CMN", "API_SYS", "API_ADM"], "API_AUD_01 giữ nguyên hợp đồng prototype; API_LOT_06 điều chỉnh lô ngoài phạm vi LAB-4 (D12); thông báo / notify-dispatch chờ Q17."),
    ("ADR-001…009", ["ADR-00"], "ADR-009 §5 EV6 (chuyển ảnh > 3 năm sang kho lạnh): nơi lưu chưa chốt, là runbook."),
    ("PARTY_QUALIFICATION_FUNC (FUNC-PA-001)", ["FUNC-PA-001", "PARTY_QUALIFICATION_FUNC"], "—"),
    ("QUALIFICATION_LIFECYCLE_TECH (TECH-PA-001)", ["TECH-PA-001"], "—"),
    ("PA_PARTY_DETAIL_SPEC", ["PA_PARTY_DETAIL"], "—"),
    ("LOT_INTAKE_FUNC (FUNC-PA-002)", ["FUNC-PA-002", "LOT_INTAKE_FUNC"], "F-011 điều chỉnh lô (LOT-05, op_lot_adjust): LAB-4 chỉ giữ ID (D12)."),
    ("PA_LOT_INTAKE_SPEC, PA_LOT_EVALUATE_SPEC", ["PA_LOT_INTAKE", "PA_LOT_EVALUATE"], "—"),
    ("TRADING_FUNC (FUNC-PA-003)", ["FUNC-PA-003", "TRADING_FUNC"], "—"),
    ("TRADE_ENTRY_APPROVAL_TECH (TECH-PA-002)", ["TECH-PA-002"], "—"),
    ("PA_TRADE_ENTRY, PA_AUCTION_RESULT, PA_TRADE_APPROVAL", ["PA_TRADE_ENTRY", "PA_AUCTION_RESULT", "PA_TRADE_APPROVAL"], "—"),
    ("DELIVERY_FUNC (FUNC-PA-004)", ["FUNC-PA-004", "DELIVERY_FUNC"], "—"),
    ("PA_DELIVERY_RECORD_SPEC", ["PA_DELIVERY_RECORD"], "—"),
    ("SETTLEMENT_FUNC (FUNC-PA-005)", ["FUNC-PA-005", "SETTLEMENT_FUNC"], "F-026 tranh chấp (STL-05/06): FUNC ghi N/A ở LAB-4, không có API / bảng / Done khi. Báo cáo R02–R12 chưa có spec."),
    ("DAY_LOCK_CORRECTION_TECH (TECH-PA-003)", ["TECH-PA-003"], "—"),
    ("PA_DAY_LOCK_SPEC, PA_CORRECTION_SPEC", ["PA_DAY_LOCK", "PA_CORRECTION"], "—"),
    ("INCENTIVE_FUNC (FUNC-PA-006)", ["FUNC-PA-006"], "—"),
    ("INCENTIVE_RULE_VERSION_TECH (TECH-PA-004)", ["TECH-PA-004"], "—"),
    ("PA_INCENTIVE_CALC_SPEC, PA_RULE_VERSION_SPEC", ["PA_INCENTIVE_CALC", "PA_RULE_VERSION"], "—"),
    ("7 tài liệu API (BM-52)", ["API_INC_03", "API_INC_07", "API_PTY_05", "API_STL_03", "API_STL_08", "API_TRD_02", "API_TRD_04"], "—"),
    ("PA_DB (28 bảng)", ["PA_DB"], "PA_DB §6: không viết script ánh xạ dữ liệu demo prototype → schema mới (production = schema mới + seed lại)."),
]
EPIC_TITLE = {e["key"]: e["title"] for e in b["epics"]}


def refs_for(tokens):
    hit = [k for k, n in nodes.items() if len(k) > 3 and any(t in (n.get("spec_refs") or "") for t in tokens)]
    return sorted(hit, key=lambda k: num(k))


def fmt_list(keys, cap=14):
    s = ", ".join(ref(k) for k in keys[:cap])
    return s + (f" … (+{len(keys) - cap})" if len(keys) > cap else "")


spec_rows = []
for name, tokens, left in SPECS:
    ks = refs_for(tokens)
    eps = sorted({k[:3] for k in ks})
    spec_rows.append(f"| {name} | {', '.join(f'{ref(e)} {e}' for e in eps)} | {len(ks)} mục: {fmt_list(ks)} | {left} |")

# ---------- constraint (完納奨励金) ----------
WHY = {
    "E07-01": "Hạn thanh toán là đầu vào của 'đúng hạn'; quy tắc ngày nghỉ còn chờ khách nên tách để đổi một chỗ.",
    "E07-02": "Bảng kết quả append-only (通常 / 差分) là nền cho mọi bước sau; migration riêng để review schema trước khi viết logic.",
    "E07-03": "Biến 'đúng hạn' (on_time / overdue / unpaid, không ân hạn) — một quy tắc, test độc lập.",
    "E07-04": "Biến 'tiền đủ điều kiện' lấy từ giá trị hiệu lực sau đính chính — sai ở đây làm sai mọi kỳ.",
    "E07-05": "Biến 'bậc 完納率' từ bảng tỷ lệ của version — đổi bảng không đụng công thức.",
    "E07-06": "Công thức làm tròn (floor, BigInt, hệ số 110/100) có test vector riêng; tách để soát số học.",
    "E07-07": "Chọn version theo ngày cuối kỳ — quy tắc thời điểm, khác với version của hạn thanh toán.",
    "E07-08": "Guard chạy kỳ (thứ tự kiểm, mã lỗi) — hai tài liệu LAB-4 ghi thứ tự khác nhau nên tách để chốt.",
    "E07-09": "Gộp theo người mua ra dòng 通常; dùng chung cho 差分 nên là hàm riêng.",
    "E07-10": "差分 kỳ trước: chọn ứng viên, tính lại theo version gốc, số âm — rủi ro cao nhất, còn 2 câu hỏi khách.",
    "E07-11": "Ghi run + 通常 + 差分 trong một transaction — phần giao dịch DB tách khỏi logic tính.",
    "E07-12": "API đọc / xuất CSV kết quả — quyền API_INC_08 còn mâu thuẫn.",
    "E07-13": "Màn hình PA_INCENTIVE_CALC chia theo khung (chạy, chi tiết 通常, chi tiết 差分).",
    "E07-14": "Test vector tách theo tầng (công thức, 差分, guard) để chứng minh từng biến đúng.",
}
e07 = next(e for e in b["epics"] if e["key"] == "E07")
con_rows = []
for i in e07["issues"]:
    kids = [c["key"] for c in i.get("children") or []]
    issue_txt = f"{ref(i['key'])} {esc(i['title'])}" + (f" → {fmt_list(kids)}" if kids else "")
    con_rows.append(f"| 完納奨励金 — {i['key']} | {issue_txt} ({all_swp[i['key']]} SWP) | {WHY.get(i['key'], '')} |")

# ---------- gaps ----------
prem_id = {}
gap_rows = []
ga = 0
for g in b["gaps"]:
    h = g["handling"]
    if h == "tạo issue làm rõ":
        x = f"Tạo issue làm rõ ({ref(g['issue_key'])} {g['issue_key']}); tạm làm theo giả định ghi ở PREMISE"
        ga += 1; pid = f"GD-{ga:02d}"; prem_id[id(g)] = pid; x += f" {pid}."
    elif h == "giả định":
        ga += 1; pid = f"GD-{ga:02d}"; prem_id[id(g)] = pid
        x = f"Giả định — PREMISE {pid} (issue {ref(g['issue_key'])})."
    else:
        x = f"Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — {esc(g['note'])} (issue {ref(g['issue_key'])})."
    gap_rows.append(f"| {esc(g['spec'])} | {esc(g['gap'])} | {x} |")

prem_rows = []
for g in b["gaps"]:
    if id(g) in prem_id:
        prem_rows.append(f"| {prem_id[id(g)]} — {esc(g['note'])} | {esc(g['spec'])}: {esc(g['gap'])} | Issue {ref(g['issue_key'])} làm theo giả định này; nếu khách trả lời khác thì sửa trong issue đó, estimate đổi ≤ 1 sub-issue. |")

# ---------- estimate ----------
LAB1 = {"E01": (71, "1. Nền tảng chung 33 + FG-01 認証 33 + F-042 lịch 5"), "E02": (34, "FG-02"), "E03": (57, "FG-03 63 − F-011 6"),
        "E04": (53, "FG-04"), "E05": (44, "FG-05"), "E06": (61, "FG-06 60 − F-026 7 + F-034 xuất kế toán 8"),
        "E07": (27, "F-027 7 + F-028 20"), "E08": (26, "F-029 10 + F-030 16"), "E09": (25, "F-040 offline"), "E10": (46, "2. Test & NFR")}
WHYDIFF = {
    "E01": "Prototype LAB-2 đã có khung Next.js + Supabase + auth; LAB-5 chỉ sửa quy ước lỗi, quyền, lịch nghiệp vụ.",
    "E02": "LAB-4 làm rõ máy trạng thái 6 trạng thái × 4 căn cứ (T01..T12) — rộng hơn LAB-1 tưởng.",
    "E03": "Màn hình danh sách lô đã có ở prototype; chỉ 2 màn hình có spec (tiếp nhận, 下見).",
    "E04": "Prototype đã có nhập giao dịch; LAB-5 thêm duyệt 2 bước, giữ chỗ, huỷ.",
    "E05": "Chỉ 1 màn hình có spec; offline tách sang E09.",
    "E06": "Đính chính sau khoá (reverse + delta) và write-guard toàn schema được thiết kế chi tiết ở LAB-4.",
    "E07": "Tăng: đề bài bắt tách 完納奨励金 theo từng biến, thêm 差分 kỳ trước (D1) và test vector — LAB-1 chưa thấy phần 差分.",
    "E08": "Maker-checker + bất biến version đã có thiết kế gọn (ADR-003).",
    "E09": "ADR-006 giới hạn offline vào 2 hàng đợi; CMN-07 chỉ làm bản tối thiểu.",
    "E10": "Chỉ test tích hợp / E2E / load; UAT, tương thích trình duyệt, security test để ngoài backlog.",
}
est_rows = []; cmp_rows = []
tot = collections.Counter()
for e in b["epics"]:
    k = e["key"]
    leaves = [x for x in leaf_swp if x.startswith(k)]
    s = sum(leaf_swp[x] for x in leaves); h = s * HOURS_PER_SWP
    n_all = sum(1 for x in nodes if x.startswith(k) and len(x) > 3)
    tot["n"] += n_all; tot["leaf"] += len(leaves); tot["s"] += s
    note = e.get("constraint") and "Ràng buộc 完納奨励金: tách theo biến" or ""
    est_rows.append(f"| {ref(k)} {k} {esc(e['title'])} | {n_all} ({len(leaves)} việc lá) | {s} | {h} | {note} |")
    l1, src = LAB1[k]; l5 = s * HOURS_PER_SWP / 8
    tot["l1"] += l1; tot["l5"] += l5
    cmp_rows.append(f"| {k} {esc(e['title'])} | {l1} MD ({src}) | {l5:g} MD | {l5 - l1:+g} MD | {WHYDIFF[k]} |")
est_rows.append(f"| **Tổng** | **{tot['n']} ({tot['leaf']} việc lá)** | **{tot['s']}** | **{tot['s'] * HOURS_PER_SWP}** | |")
cmp_rows.append(f"| **Phần có trong backlog** | **{tot['l1']} MD** | **{tot['l5']:g} MD** | **{tot['l5'] - tot['l1']:+g} MD** | |")
cmp_rows.append("| Ngoài backlog LAB-5 | 0. Yêu cầu & thiết kế 49, FG-08 通知 15, FG-09 báo cáo 51 (trừ F-034), FG-10 監査 20, F-041/F-043 15, 3. Infra 34, 4. SCOPE-06 93, 5. PM/BrSE 200 | — | — | Thiết kế đã làm ở LAB-4; báo cáo, thông báo, audit chưa có spec LAB-4 (xem task-breakdown); PM/BrSE, infra, UAT không chấm SWP. |")

reps = [i for i in swp["issues"] if i["calibration"]["isRepresentative"]]
REASON = {"minimum": "điểm thấp nhất", "lower-median": "trung vị", "maximum": "điểm cao nhất", "outlier": "lệch xa trung vị",
          "lowest-confidence": "độ tin cậy thấp nhất", "split-boundary": "đề nghị tách", "coverage-fill": "bổ sung loại việc"}
rep_rows = []
for i in sorted(reps, key=lambda x: x["finalSWP"]):
    rep_rows.append(f"| #{i['issueRef'].split('#')[1]} {esc(i['title'])} ({', '.join(REASON.get(r, r) for r in i['calibration']['selectionReasons'])}) | Scope {i['initialScope']} × Complexity {i['initialComplexity']} → **{i['initialSWP']} SWP** — {esc(i['rationale'])} | {i['finalSWP']} SWP (giữ) | {{{{why_{i['issueRef'].split('#')[1]}}}}} |")

# ---------- progress ----------
s1 = [k for k, s in plan["sprint_of"].items() if s == 1 and k in leaf_swp]
st = collections.defaultdict(list)
for k in s1: st[plan["status_of"].get(k, "Todo")].append(k)
NOTE = {"Done": "Đã merge + đạt Done khi; 7 issue Làm rõ đã có câu trả lời của khách.",
        "In Review": "Chờ review code (khung test CI, giám sát health).",
        "In Progress": "Job chuyển ngày, hộp chờ duyệt, file đính kèm — chuyển sang Sprint 2.",
        "Blocked": "Chờ khách: TOTP (E01-04.4 chặn E01-04.2), phạm vi kỳ thưởng (E07-10.4), CMN-07 (E09-04.1).",
        "Todo": "E01-04.3 chưa bắt đầu (cần E01-04.2)."}
st_rows = []
for s in ["Done", "In Review", "In Progress", "Blocked", "Todo"]:
    ks = sorted(st[s], key=num)
    st_rows.append(f"| {s} | {len(ks)} | {sum(leaf_swp[k] for k in ks)} | {NOTE[s]} Issue: {', '.join(ref(k) for k in ks)} |")
st_rows.append(f"| **Tổng Sprint 1** | **{len(s1)}** | **{sum(leaf_swp[k] for k in s1)}** | Cam kết 99 SWP ≈ 396 giờ |")

DAYS = ["01-04", "01-05", "01-06", "01-07", "01-08", "01-11", "01-12", "01-13", "01-14", "01-15"]
ACTUAL = [99, 97, 92, 87, 79, 73, 65, 53, 44, 36]
EVENT = ["Kickoff, tạo Supabase staging / production; chưa xong việc nào",
         "E01-04.1 seed quyền (2)",
         "Khách trả lời 3 câu Làm rõ: E02-06, E07-01.4, E04-08 (5)",
         "E01-02.1 toApiError (3), E05-06 (2)",
         "E01-01 migration + pipeline (8)",
         "E01-02.2 route-utils (4), E02-07 (2)",
         "E01-03.1 migration bảo vệ dữ liệu (8)",
         "E01-05.1 lịch, E01-02.3 api-client, E01-06.1 cron (12)",
         "E01-03.2 audit + op_*, E01-07.1 /me, E07-10.3 (9)",
         "E01-05.2, E01-05.3, E07-12.4 (8); E01-04.4 vẫn chờ khách"]
ideal = lambda i: 99 - 9.9 * (i + 1)
bd_rows = [f"| 2027-{DAYS[i]} | {ideal(i):.1f} | {ACTUAL[i]} | {ACTUAL[i] - ideal(i):+.1f} | {EVENT[i]} |" for i in range(10)]
bd_rows.insert(0, "| 2027-01-04 (đầu ngày) | 99.0 | 99 | 0 | Cam kết sprint |")

# burndown svg
Wd, Ht, L, T, R, B = 720, 360, 60, 30, 20, 60
x = lambda i: L + (Wd - L - R) * i / 10
y = lambda v: T + (Ht - T - B) * (1 - v / 100)
ideal_pts = " ".join(f"{x(i):.1f},{y(99 - 9.9 * i):.1f}" for i in range(11))
act_pts = " ".join(f"{x(i):.1f},{y(v):.1f}" for i, v in enumerate([99] + ACTUAL))
svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Ht}" font-family="sans-serif" font-size="12">',
       f'<rect width="{Wd}" height="{Ht}" fill="#fff"/>',
       f'<text x="{L}" y="18" font-size="14" font-weight="bold">Burndown Sprint 1 (2027-01-04 → 01-15) — SWP còn lại</text>']
for v in range(0, 101, 20):
    svg.append(f'<line x1="{L}" x2="{Wd - R}" y1="{y(v):.1f}" y2="{y(v):.1f}" stroke="#e5e5e5"/><text x="{L - 8}" y="{y(v) + 4:.1f}" text-anchor="end">{v}</text>')
for i, dname in enumerate(["start"] + DAYS):
    svg.append(f'<text x="{x(i):.1f}" y="{Ht - B + 18}" text-anchor="middle">{dname}</text>')
svg.append(f'<polyline points="{ideal_pts}" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4"/>')
svg.append(f'<polyline points="{act_pts}" fill="none" stroke="#d93025" stroke-width="2.5"/>')
for i, v in enumerate([99] + ACTUAL):
    svg.append(f'<circle cx="{x(i):.1f}" cy="{y(v):.1f}" r="3" fill="#d93025"/>')
svg.append(f'<text x="{x(10) - 4:.1f}" y="{y(36) - 8:.1f}" text-anchor="end" fill="#d93025">36 SWP chưa xong</text>')
svg.append(f'<line x1="{Wd - 250}" x2="{Wd - 220}" y1="{Ht - 18}" y2="{Ht - 18}" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4"/><text x="{Wd - 214}" y="{Ht - 14}">Lý tưởng</text>')
svg.append(f'<line x1="{Wd - 140}" x2="{Wd - 110}" y1="{Ht - 18}" y2="{Ht - 18}" stroke="#d93025" stroke-width="2.5"/><text x="{Wd - 104}" y="{Ht - 14}">Thực tế</text>')
svg.append("</svg>")
(REPO / "images").mkdir(exist_ok=True)
(REPO / "images" / "burndown-sprint1.svg").write_text("\n".join(svg), encoding="utf-8")

sprint_rows = []
for s in range(1, 7):
    ks = [k for k, v in plan["sprint_of"].items() if v == s and k in leaf_swp]
    eps = sorted({k[:3] for k in ks})
    sprint_rows.append(f"| Sprint {s} | {len(ks)} | {sum(leaf_swp[k] for k in ks)} | {', '.join(eps)} |")

data = {
    "spec_rows": "\n".join(spec_rows), "con_rows": "\n".join(con_rows), "gap_rows": "\n".join(gap_rows),
    "prem_rows": "\n".join(prem_rows), "est_rows": "\n".join(est_rows), "cmp_rows": "\n".join(cmp_rows),
    "rep_rows": "\n".join(rep_rows), "st_rows": "\n".join(st_rows), "bd_rows": "\n".join(bd_rows),
    "sprint_rows": "\n".join(sprint_rows), "n_items": str(tot["n"] + len(b["epics"])), "n_leaf": str(tot["leaf"]),
    "total_swp": str(tot["s"]), "total_h": str(tot["s"] * HOURS_PER_SWP), "n_gap": str(len(b["gaps"])),
    "n_prem": str(len(prem_rows)),
    "why_15": "Chỉ là một câu hỏi gửi khách kèm cập nhật spec, không viết code; 1 SWP ≈ 4 giờ là đủ (thời gian chờ khách không tính là effort).",
    "why_88": "Hai endpoint đọc, có trường tính toán và ẩn trường theo vai; 4 SWP (16 giờ) hợp lý vì prototype đã có màn hình danh sách giao hàng.",
    "why_95": "Trigger phủ mọi bảng có ngày, cộng advisory lock, là chỗ rủi ro nhất của E06; 10 SWP (điểm cao nhất backlog) tương xứng. Nếu Sprint 4 thấy vượt thì tách trigger và cờ ngoại lệ.",
    "why_2": "Gồm migration CLI, hai project Supabase và bước CI; 8 SWP (≈ 4 ngày) phản ánh việc cấu hình nhiều môi trường dù không có logic khó.",
    "why_101": "Độ tin cậy thấp vì chưa có nguồn dữ liệu; giữ 3 SWP cho phần code điều kiện. Rủi ro được tách sang việc Làm rõ #177 thay vì tăng điểm (theo rubric: thiếu thông tin hạ độ tin cậy, không tăng trục).",
}
for tpl in W.glob("tpl/*.md"):
    text = tpl.read_text(encoding="utf-8")
    for k, v in data.items():
        text = text.replace("{{" + k + "}}", v)
    for k, v in data.items():
        text = text.replace("{{" + k + "}}", v)
    text = re.sub(r"\{\{#(E\d\d[-.0-9]*)\}\}", lambda mt: f"#{num(mt.group(1))} ({mt.group(1)})", text)
    (REPO / tpl.name).write_text(text, encoding="utf-8")
    left = re.findall(r"\{\{[a-z_0-9]+\}\}", text)
    print(tpl.name, "unfilled:", left)
