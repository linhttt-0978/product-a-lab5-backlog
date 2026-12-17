# Product A — Backlog, GitHub Project và báo cáo tiến độ (LAB-5)

**Mã học viên:** linhttt-0978 · **Đề tài:** Product A — hệ thống vận hành chợ cá đầu mối (産地市場)

## Tổng quan

- **Nguồn break task:** bộ spec LAB-4 bản nộp ngày **2026-12-16** (`lab4-specs.zip`, chuẩn BM-2-901: 11 SPEC màn hình, 6 FUNC, 4 TECH, 7 API, PA_DB, system design, ADR-001…009).
- **PREMISE có thay đổi không:** **Có — chỉ thêm giả định, không bỏ chức năng.** LAB-5 không sửa file spec LAB-4. Khi break task gặp 26 chỗ hở hoặc mâu thuẫn trong spec; 19 chỗ được xử lý bằng giả định có ghi lại. Chi tiết ở [PREMISE.md](PREMISE.md).
- **Quy mô backlog:** 10 epic → 190 item trên Project, trong đó 140 việc lá được chấm SWP. Tổng **576 SWP ≈ 2304 giờ** (1 SWP = 4 giờ).
- **Ràng buộc đặc thù:** logic 完納奨励金 nằm ở epic E07 (#116), tách thành 14 issue và 28 việc lá theo từng biến nghiệp vụ, không gộp thành một task lớn.
- **Sprint giả lập:** **Sprint 1** (2027-01-04 → 2027-01-15, 2 tuần). Cam kết 99 SWP, kết thúc sprint còn 36 SWP chưa xong. Xem [progress-report.md](progress-report.md).

## Liên kết

| Mục | Link |
|---|---|
| Repo (public) | https://github.com/linhttt-0978/product-a-lab5-backlog |
| GitHub Project (public) | https://github.com/users/linhttt-0978/projects/1 |
| Báo cáo HTML của skill SWP | [`swp-report/estimate-swp-report.html`](swp-report/estimate-swp-report.html) — xem bản render: https://htmlpreview.github.io/?https://github.com/linhttt-0978/product-a-lab5-backlog/blob/main/swp-report/estimate-swp-report.html |

Đã mở thử bằng cửa sổ ẩn danh ngày 2026-12-17: repo, Project và báo cáo HTML đều xem được khi không đăng nhập (trước đó, ngày 2026-12-16, truy cập không kèm token cũng đều trả HTTP 200).

## Cấu trúc repo

| File / thư mục | Nội dung |
|---|---|
| `README.md` | File này: tổng quan, link, cấu trúc, bảng Spec → epic |
| `PREMISE.md` | Thay đổi so với LAB-4: sửa spec (đề xuất), giả định thêm, hướng đã chốt |
| `task-breakdown.md` | Nguyên tắc tách việc, bảng Spec → issue, bảng ràng buộc 完納奨励金, chỗ hở của spec LAB-4 |
| `estimate.md` | Issue mẫu skill chọn để duyệt, quy tắc quy giờ, tổng theo epic, so sánh với estimate LAB-1 |
| `progress-report.md` | Báo cáo Sprint 1: trạng thái, burndown, rủi ro trễ |
| `AI-report.md` | Skill và prompt đã dùng, cách review đầu ra AI, bài học |
| `swp-report/estimate-swp-report.html` | Báo cáo HTML do skill `tkm:estimate-swp` sinh ra (file gốc, không sửa tay) |
| `images/burndown-sprint1.svg` | Biểu đồ burndown Sprint 1 |
| `skills/` | Script dùng để đẩy backlog, ghi SWP / giờ / sprint lên Project và sinh bảng tài liệu |

## Spec → epic

| Spec (LAB-4) | Epic | Ghi chú |
|---|---|---|
| PA_SYSTEM_DESIGN, api-conventions, error-codes, api-list (CMN / SYS / ADM), ADR-001/002/005/008/009, PA_DB §5.6, §6 | #1 — E01 Nền tảng & quy ước chung | Làm trước tiên vì mọi epic khác dùng chung. MFA AAL2 phải chờ câu trả lời về màn hình đăng ký TOTP (#15). |
| PARTY_QUALIFICATION_FUNC, QUALIFICATION_LIFECYCLE_TECH, PA_PARTY_DETAIL, API_PTY_01..09, ADR-004 | #28 — E02 Tư cách tham gia | Nghiệp vụ riêng của chợ Nhật (許可 / 承認 / 市場登録 / 取引地点登録), nhãn `rang-buoc:nghiep-vu-nhat`. |
| LOT_INTAKE_FUNC, PA_LOT_INTAKE, PA_LOT_EVALUATE, API_LOT_01..05 | #51 — E03 Tiếp nhận lô & 下見 | F-011 (điều chỉnh lô) ngoài phạm vi LAB-4. |
| TRADING_FUNC, TRADE_ENTRY_APPROVAL_TECH, PA_TRADE_ENTRY, PA_AUCTION_RESULT, PA_TRADE_APPROVAL, API_TRD_01..06 | #64 — E04 Giao dịch 相対 / せり + duyệt 2 bước | Duyệt 2 bước có tách quyền (SoD). |
| DELIVERY_FUNC, PA_DELIVERY_RECORD, API_DLV_01..05 | #82 — E05 Giao hàng | Phần offline tách sang E09. |
| SETTLEMENT_FUNC, DAY_LOCK_CORRECTION_TECH, PA_DAY_LOCK, PA_CORRECTION, API_STL_01..10, API_EXP_01, ADR-007 | #93 — E06 Khoá ngày & đính chính sau khoá | Đính chính dạng reverse + delta, không sửa đè. Blocker (b) chưa có nguồn dữ liệu (#101). |
| INCENTIVE_FUNC §2.1-2.9, INCENTIVE_RULE_VERSION_TECH §4.5-4.10, PA_INCENTIVE_CALC, API_INC_01..04, 08, 09 | #116 — E07 完納奨励金 | **Ràng buộc đề bài:** tách theo từng biến (hạn thanh toán, đúng hạn, tiền đủ điều kiện, bậc 完納率, công thức, version, guard, 差分). |
| INCENTIVE_RULE_VERSION_TECH §2-4.4, PA_RULE_VERSION, API_INC_05..07, 10, 11, ADR-003 | #151 — E08 Version 業務規程 / tỷ lệ | Maker-checker, tối đa 4 lần/năm; E07 dùng version này. |
| ADR-006, LOT_INTAKE_FUNC §2.3-2.4, PA_DELIVERY_RECORD §4.1 F | #166 — E09 Offline | CMN-07 chưa có spec, chỉ làm bản tối thiểu sau khi làm rõ (#177). |
| PA_SYSTEM_DESIGN §8-9 (AC1-AC5), "Done khi" của TECH-PA-001..004 | #180 — E10 Kiểm thử tích hợp & dữ liệu test | E2E theo 5 kịch bản AC và load test p95 ≤ 2 giây. |
