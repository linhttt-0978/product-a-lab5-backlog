# AI-report — LAB-5

Công cụ: Claude Code (Opus 5.5 làm agent chính, Sonnet làm worker chấm điểm), bộ skill Takumi (`tkm:*`), `gh` CLI và GitHub GraphQL API.

## 1. Skill và prompt theo từng việc

| Việc | Skill / agent | Prompt / cách gọi (tóm tắt) | Đầu ra |
|---|---|---|---|
| Break task | 1 subagent `general-purpose` đọc bộ spec LAB-4 | "Đọc README, PREMISE, PL-decisions, FUNC / TECH / SPEC / API / PA_DB của LAB-4. Tách thành epic → issue → sub-issue. Mỗi việc lá do một vai làm, có 'Done khi' lấy từ spec. 完納奨励金 tách theo từng biến. Ghi chỗ spec hở / mâu thuẫn và phần spec chưa thành issue kèm lý do. Body tiếng Việt, tự viết, không chép RFP." | `backlog.json`: 10 epic, 40 issue, 140 việc lá, 26 chỗ hở, 18 phần ngoài backlog |
| Đẩy lên GitHub | Script `skills/push_backlog.py` (agent viết, chạy bằng `gh`) | Tạo issue có nhãn, nối sub-issue bằng REST `sub_issues`, thêm vào Project, đặt field Loại / Status / Phụ trách | 190 issue (#1–#190), 0 trùng |
| Chấm SWP | Skill **`tkm:estimate-swp`**, chạy `https://github.com/users/linhttt-0978/projects/1 --no-push-kpi`, mức `medium` | Skill đọc Project (chỉ đọc, mỗi lệnh gọi qua `tool_policy.py`) → `selection.py` chọn 140 việc lá + 50 cha → `orchestration.py` chia 5 lô × 28 → 5 worker chấm Scope × Complexity theo rubric → `estimate_swp.py validate / select` → hỏi người duyệt 5 issue mẫu → `calibrate --accept-all` → `render` | `swp-report/estimate-swp-report.html`, tổng 576 SWP |
| **Agent ghi SWP lên Project** | Script `skills/write_swp_hours.py` (agent viết sau khi skill xong) | Skill chỉ đọc, không có quyền ghi. Script đọc `finalSWP` từ payload **đã qua validate** của skill, gọi GraphQL `updateProjectV2ItemFieldValue` ghi field `SWP` và `Giờ ước lượng = SWP × 4` cho 190 item. Issue cha nhận tổng của con do skill tính sẵn. | Field SWP / Giờ trên Project; kiểm lại bằng `gh project item-list`: 190/190 item có SWP |
| Quy giờ | Agent đề xuất, dựa trên quy ước LAB-1 | "Dùng một hệ số giờ/SWP, giải thích vì sao, áp cùng một hằng số trong script" | 1 SWP = 4 giờ, xem estimate.md |
| Báo cáo tiến độ | Script `skills/plan_sprints.py`, `skills/write_sprint_fields.py`, `skills/build_docs.py` | Xếp sprint tham lam theo thứ tự phụ thuộc giữa các epic, trần 100 SWP/sprint. Giả lập trạng thái cuối Sprint 1. Ghi Iteration / Status lên Project và đóng issue Done. Sinh bảng trạng thái, burndown (SVG) và các bảng tài liệu trực tiếp từ dữ liệu Project. | progress-report.md, `images/burndown-sprint1.svg` |

## 2. Review đầu ra AI

**Quality gate dùng ở lab này:** máy kiểm tra trước, người quyết định sau.

| Bước | AI / script tự kiểm | Người review | Vấn đề phát hiện → cách xử lý |
|---|---|---|---|
| Break task | Quét body tìm đoạn tiếng Nhật dài liền nhau (dấu hiệu chép RFP): 0 đoạn. Quét tên khách thật và chuỗi giống key: không có. | Agent chính đọc lại toàn cây 190 mục và mẫu body của E07. Bạn chọn cách tổ chức (repo mới, field Phụ trách theo vai, sprint 2 tuần). | Giữ nguyên số mục. Ghi 4 việc có thể cắt nếu thiếu thời gian (E04-06.4, E06-04.1, E09-04.2, E10-03). |
| Đẩy issue | Kiểm số item trên Project = 190; nhóm theo tiền tố mã: 0 trùng | — | Lần chạy đầu dừng ở #49 vì lỗi "Content already exists" khi thêm item vào Project. Đã sửa script cho chạy lại an toàn (bỏ qua issue đã có theo mã, bỏ qua sub-issue đã nối) và chạy tiếp, không tạo trùng. |
| Chấm SWP | `estimate_swp.py validate`: enum, chữ ký, ô ma trận, tổng của cha. Cả 140 dòng hợp lệ. | Bạn duyệt 5 issue mẫu skill chọn (thấp nhất / trung vị / cao nhất / lệch xa / độ tin cậy thấp) và chọn **"Đồng ý cả 5 mẫu"**. | (1) Worker chuẩn của skill (`tkm:estimate-swp-worker`) không có công cụ đọc file nên trả về 0 dòng. Nó đúng khi không bịa kết quả. Đã chạy lại bằng 5 agent Sonnet chỉ được đọc 2 file và ghi 1 file; ghi vào caveat của báo cáo HTML. (2) `orchestration.py` đọc stdin bằng cp1252 làm vỡ chữ tiếng Việt → chạy với `PYTHONUTF8=1`. (3) Render từ chối đường dẫn sai quy ước → đổi về `.takumi/outputs/artifacts/estimate-swp-<thời điểm>-<nguồn>/report.html`. |
| Ghi SWP / giờ | Đọc lại Project sau khi ghi: 190/190 có SWP; tổng việc lá khớp payload (576) | — | GraphQL từ chối số truyền dạng chuỗi (`Float!`) → đổi sang `-F`. |
| Báo cáo tiến độ | Burndown và bảng trạng thái được tính từ cùng một file kế hoạch (`sprint-plan-rollup.json`); tổng Done 63 = 99 − 36 | Agent chính đối chiếu ngày xong của từng việc với đường thực tế | Bản nháp đầu có sự kiện trong ngày không khớp số liệu (ví dụ ngày 3 ghi xong 11 SWP nhưng đường chỉ giảm 4). Đã gán ngày xong cho từng issue Done rồi tính lại đường thực tế từ đó. |

**Đánh giá độ tin cậy của báo cáo do AI soạn (P2-11).** Các chỗ "đẹp" hoặc thiếu mà người đọc cần biết:

- **Review SWP còn mỏng.** Chọn "Đồng ý cả 5 mẫu" ngay ở câu đầu nghĩa là con người không thực sự so 5 issue với kinh nghiệm thực tế. Báo cáo HTML ghi `accepted`, nghe như đã được duyệt kỹ. Lần sau nên duyệt từng issue, ít nhất với issue điểm cao nhất (#95) và issue độ tin cậy thấp (#101).
- **Chỉ có một mô hình chấm** (mức `medium`). Không có mô hình thứ hai để lộ chỗ bất đồng; chạy `--level high` sẽ cho biết issue nào nên xem lại.
- **Tổng 576 SWP thấp hơn LAB-1 khoảng 35%.** Một phần là thật (đã có prototype, chỉ có 11/56 màn hình). Một phần có thể do AI đánh giá lạc quan, vì worker được dặn "phần lớn nên nằm ở Scope 1–5". Velocity Sprint 1 chỉ đạt 64% cam kết là dấu hiệu sớm của việc estimate thấp.
- **Toàn bộ dữ liệu sprint là giả lập** (ai làm gì, ngày nào xong). Báo cáo ghi rõ điều này ở đầu, không trình bày như dữ liệu thật.
- **Thiếu:** chưa tính PM/BrSE, infra, UAT, báo cáo R02–R12, thông báo email. Các mục này nằm ở "Ngoài backlog", không được chấm SWP.

## 3. Điều đặc biệt, điều làm tốt, điều cần cải thiện

**Đặc biệt.** Ràng buộc 完納奨励金 buộc phải tách theo từng biến nghiệp vụ. Nhờ vậy lộ ra phần 差分 kỳ trước và hai mâu thuẫn giữa TECH-PA-003 và TECH-PA-004 (phạm vi kỳ, nguồn 差分) mà estimate LAB-1 không thấy. E07 vì thế cao hơn LAB-1 (43 MD so với 27 MD).

**Làm tốt.**

- Mọi số trong tài liệu (bảng trạng thái, tổng theo epic, burndown, số issue) được sinh bằng script từ cùng dữ liệu đã ghi lên Project, nên không lệch giữa tài liệu và Project.
- Script chạy lại an toàn: lỗi giữa chừng không tạo issue trùng.
- Worker không bịa kết quả khi thiếu dữ liệu.

**Cần cải thiện.**

1. Review mẫu SWP thật sự từng issue, không bấm "đồng ý tất cả".
2. Chạy skill SWP ở `--level high` để có người chấm thứ hai.
3. Sau Sprint 1, chỉnh hệ số giờ/SWP theo velocity thật thay vì giữ 4 giờ.
4. Tách nhỏ các việc nền tảng 8 SWP (E01-01, E01-03.1) để burndown phản ánh tiến độ sớm hơn.
5. Xếp sprint theo cả tải từng vai (BE / FE), không chỉ theo thứ tự epic. Rủi ro R3 sinh ra từ đây.
