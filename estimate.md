# Estimate — SWP và giờ

**Báo cáo HTML của skill:** [`swp-report/estimate-swp-report.html`](swp-report/estimate-swp-report.html). Xem bản render qua link [htmlpreview](https://htmlpreview.github.io/?https://github.com/linhttt-0978/product-a-lab5-backlog/blob/main/swp-report/estimate-swp-report.html).

Skill `tkm:estimate-swp` đọc Project 1 (chỉ đọc), chấm 140 việc lá theo hai trục: **Scope** ∈ {1, 2, 3, 5, 8, 13} và **Complexity** ∈ {0, 1, 2, 3, 5, 8}. SWP lấy từ ô tương ứng trong ma trận cố định. Epic và issue cha không được chấm trực tiếp mà lấy tổng điểm của các con. Kết quả: **576 SWP**, trạng thái hiệu chỉnh `accepted`. Không đẩy lên KPI Insight (`--no-push-kpi`) vì project này không đồng bộ với KPI Insight.

## 1. Issue mẫu skill chọn để kiểm tra

Skill chọn 5 issue theo luật cố định: điểm thấp nhất, trung vị, cao nhất, lệch xa trung vị, độ tin cậy thấp nhất. Skill hỏi mình lần lượt từng issue: chọn mức khó, rồi chọn điểm. Ngay ở câu đầu, mình chọn **"Đồng ý cả 5 mẫu"** nên không có dòng nào bị đổi điểm, và skill không lan hiệu chỉnh sang issue cùng nhóm. Cột "Lý do" ghi vì sao mình giữ điểm, sau khi đã đọc lại phần chấm của AI. Phần giải thích sau mũi tên ở cột thứ hai là nguyên văn rationale tiếng Anh do skill sinh ra.

| Issue | Skill chấm (Scope × Complexity → SWP) | Bạn chốt | Lý do |
|---|---|---|---|
| #15 [E01-04.4] Làm rõ: luồng đăng ký TOTP / màn hình CMN-01..03 trước khi bật AAL2 (điểm thấp nhất) | Scope 1 × Complexity 1 → **1 SWP** — One clarification question about TOTP enrollment and login screens before enabling AAL2, with a spec decision, is one localized change path, so Scope 1. Three options and a wide impact on ROLE-005..008 APIs require a bounded decision, so Complexity 1. | 1 SWP (giữ) | Chỉ là một câu hỏi gửi khách kèm cập nhật spec, không viết code; 1 SWP ≈ 4 giờ là đủ (thời gian chờ khách không tính là effort). |
| #101 [E06-02.4] Blocker (b) PA_LOCK_BLOCKED_DELIVERY: lần giao chưa đối soát (độ tin cậy thấp nhất) | Scope 2 × Complexity 1 → **3 SWP** — Scope 2: one extra blocker condition inside op_day_lock plus a 409 error code and a blockers payload. Complexity 1: a bounded status condition, but the server-side data source is not yet decided, which lowers confidence rather than raising the axes. | 3 SWP (giữ) | Độ tin cậy thấp vì chưa có nguồn dữ liệu; giữ 3 SWP cho phần code điều kiện. Rủi ro được tách sang việc Làm rõ #177 thay vì tăng điểm (theo rubric: thiếu thông tin hạ độ tin cậy, không tăng trục). |
| #88 [E05-04] API_DLV_01/02: danh sách (持越し), chi tiết + quan hệ đối soát (trung vị) | Scope 3 × Complexity 1 → **4 SWP** — Two read endpoints, a list and a detail with optional settlement include, computing remaining_qty, carry_over and lock flags, exception kinds, and role-dependent field hiding. Logic is derived-field querying with ordinary permission handling. | 4 SWP (giữ) | Hai endpoint đọc, có trường tính toán và ẩn trường theo vai; 4 SWP (16 giờ) hợp lý vì prototype đã có màn hình danh sách giao hàng. |
| #2 [E01-01] Khung migration Supabase CLI từ schema prototype + pipeline (lệch xa trung vị) | Scope 5 × Complexity 2 → **8 SWP** — Scope: migration scaffold with baseline from schema.sql, separate staging and production Supabase projects, a CI migration step before deploy and Vercel preview pointing to staging. Complexity: baseline must reproduce the prototype schema exactly and ordering of migration-before-deploy needs care, but no data migration. | 8 SWP (giữ) | Gồm migration CLI, hai project Supabase và bước CI; 8 SWP (≈ 4 ngày) phản ánh việc cấu hình nhiều môi trường dù không có logic khó. |
| #95 [E06-01.1] guard_locked_day: trigger + advisory lock + cờ stock_movement / delivery (điểm cao nhất) | Scope 5 × Complexity 3 → **10 SWP** — Creates day_locks and unlock_requests tables and a generic trigger function attached to every date-bearing table, resolving the date from the row or its parent, so breadth is a schema-wide safety net. Shared advisory locks plus flag-based exceptions that permit only specific columns on lots and trades give material concurrency and state reasoning. | 10 SWP (giữ) | Trigger phủ mọi bảng có ngày, cộng advisory lock, là chỗ rủi ro nhất của E06; 10 SWP (điểm cao nhất backlog) tương xứng. Nếu Sprint 4 thấy vượt thì tách trigger và cờ ngoại lệ. |

## 2. Quy đổi SWP → giờ

- **Cách làm:** giờ = SWP × **4**, áp cho mọi việc lá. Issue cha và epic: giờ = tổng giờ của con. Không làm tròn thêm.
- **Vì sao:** (1) LAB-1 dùng quy ước "1 điểm ≈ 0,5 MD = 4 giờ"; dùng cùng hệ số thì so sánh LAB-1 / LAB-5 ở mục 4 mới có nghĩa. (2) Đội chưa có số liệu giờ/điểm lịch sử: project không có trên KPI Insight, nên skill `tkm:ki-pm-estimate` không cho được hệ số thực tế. (3) Một hệ số duy nhất dễ kiểm tra; sau Sprint 1 sẽ chỉnh theo velocity thật (xem progress-report).
- **Quy tắc:** không cộng buffer vào từng việc. Rủi ro được tách thành việc "Làm rõ" hoặc ghi ở bảng rủi ro. Thời gian chờ khách trả lời không tính là effort.
- **Áp dụng nhất quán:** script `skills/write_swp_hours.py` đọc SWP đã duyệt từ payload của skill (`finalSWP`), rồi ghi cả hai field `SWP` và `Giờ ước lượng` cho đủ 190 item trên Project bằng cùng một hằng số `HOURS_PER_SWP = 4`. Không có ô nào nhập tay.

## 3. Tổng theo epic

| Epic | Số issue | Tổng SWP | Tổng giờ | Ghi chú |
|---|---|---|---|---|
| #1 E01 Nền tảng & quy ước chung | 26 (20 việc lá) | 82 | 328 |  |
| #28 E02 Tư cách tham gia (許可 / 承認 / 市場登録 / 取引地点登録) | 22 (18 việc lá) | 70 | 280 |  |
| #51 E03 Tiếp nhận lô & 下見 | 12 (9 việc lá) | 39 | 156 |  |
| #64 E04 Giao dịch 相対 / せり + duyệt 2 bước | 17 (14 việc lá) | 57 | 228 |  |
| #82 E05 Giao hàng | 10 (8 việc lá) | 36 | 144 |  |
| #93 E06 Khoá ngày & đính chính sau khoá | 22 (16 việc lá) | 81 | 324 |  |
| #116 E07 完納奨励金 (tính thưởng thanh toán đúng hạn) | 34 (28 việc lá) | 86 | 344 | Ràng buộc 完納奨励金: tách theo biến |
| #151 E08 Version 業務規程 / tỷ lệ (maker-checker) | 14 (10 việc lá) | 40 | 160 |  |
| #166 E09 Offline (hàng đợi lô + giao hàng, danh sách đối chiếu CMN-07) | 13 (9 việc lá) | 37 | 148 |  |
| #180 E10 Kiểm thử tích hợp & dữ liệu test | 10 (8 việc lá) | 48 | 192 |  |
| **Tổng** | **180 (140 việc lá)** | **576** | **2304** | |

Xếp sprint (năng lực khoảng 100 SWP/sprint, xem PREMISE GD-P1):

| Sprint | Số việc lá | SWP | Epic |
|---|---|---|---|
| Sprint 1 | 29 | 99 | E01, E02, E04, E05, E07, E09 |
| Sprint 2 | 23 | 95 | E02, E08 |
| Sprint 3 | 24 | 97 | E03, E04, E08 |
| Sprint 4 | 19 | 98 | E04, E05, E06 |
| Sprint 5 | 26 | 92 | E06, E07 |
| Sprint 6 | 19 | 95 | E07, E09, E10 |

## 4. So sánh với estimate LAB-1

LAB-1 tính theo MD cho từng hạng mục chức năng (F-xxx). LAB-5 đổi sang MD bằng cách: MD = giờ ÷ 8 = SWP ÷ 2.

| Phần | LAB-1 | LAB-5 | Chênh | Vì sao |
|---|---|---|---|---|
| E01 Nền tảng & quy ước chung | 71 MD (1. Nền tảng chung 33 + FG-01 認証 33 + F-042 lịch 5) | 41 MD | -30 MD | Prototype LAB-2 đã có khung Next.js + Supabase + auth; LAB-5 chỉ sửa quy ước lỗi, quyền, lịch nghiệp vụ. |
| E02 Tư cách tham gia (許可 / 承認 / 市場登録 / 取引地点登録) | 34 MD (FG-02) | 35 MD | +1 MD | LAB-4 làm rõ máy trạng thái 6 trạng thái × 4 căn cứ (T01..T12) — rộng hơn LAB-1 tưởng. |
| E03 Tiếp nhận lô & 下見 | 57 MD (FG-03 63 − F-011 6) | 19.5 MD | -37.5 MD | Màn hình danh sách lô đã có ở prototype; chỉ 2 màn hình có spec (tiếp nhận, 下見). |
| E04 Giao dịch 相対 / せり + duyệt 2 bước | 53 MD (FG-04) | 28.5 MD | -24.5 MD | Prototype đã có nhập giao dịch; LAB-5 thêm duyệt 2 bước, giữ chỗ, huỷ. |
| E05 Giao hàng | 44 MD (FG-05) | 18 MD | -26 MD | Chỉ 1 màn hình có spec; offline tách sang E09. |
| E06 Khoá ngày & đính chính sau khoá | 61 MD (FG-06 60 − F-026 7 + F-034 xuất kế toán 8) | 40.5 MD | -20.5 MD | Đính chính sau khoá (reverse + delta) và write-guard toàn schema được thiết kế chi tiết ở LAB-4. |
| E07 完納奨励金 (tính thưởng thanh toán đúng hạn) | 27 MD (F-027 7 + F-028 20) | 43 MD | +16 MD | Tăng: đề bài bắt tách 完納奨励金 theo từng biến, thêm 差分 kỳ trước (D1) và test vector — LAB-1 chưa thấy phần 差分. |
| E08 Version 業務規程 / tỷ lệ (maker-checker) | 26 MD (F-029 10 + F-030 16) | 20 MD | -6 MD | Maker-checker + bất biến version đã có thiết kế gọn (ADR-003). |
| E09 Offline (hàng đợi lô + giao hàng, danh sách đối chiếu CMN-07) | 25 MD (F-040 offline) | 18.5 MD | -6.5 MD | ADR-006 giới hạn offline vào 2 hàng đợi; CMN-07 chỉ làm bản tối thiểu. |
| E10 Kiểm thử tích hợp & dữ liệu test | 46 MD (2. Test & NFR) | 24 MD | -22 MD | Chỉ test tích hợp / E2E / load; UAT, tương thích trình duyệt, security test để ngoài backlog. |
| **Phần có trong backlog** | **444 MD** | **288 MD** | **-156 MD** | |
| Ngoài backlog LAB-5 | 0. Yêu cầu & thiết kế 49, FG-08 通知 15, FG-09 báo cáo 51 (trừ F-034), FG-10 監査 20, F-041/F-043 15, 3. Infra 34, 4. SCOPE-06 93, 5. PM/BrSE 200 | — | — | Thiết kế đã làm ở LAB-4; báo cáo, thông báo, audit chưa có spec LAB-4 (xem task-breakdown); PM/BrSE, infra, UAT không chấm SWP. |

**Nhận xét chung:** LAB-5 thấp hơn LAB-1 khoảng 35% ở phần phát triển. Lý do chính là prototype LAB-2 đã có, và LAB-4 chỉ viết spec chi tiết cho 11/56 màn hình nên backlog chỉ tính các màn hình này. Ngược lại, E07 (完納奨励金) cao hơn LAB-1 vì tách nhỏ theo biến làm lộ thêm phần 差分 kỳ trước và bộ test vector. Đây là chỗ LAB-1 estimate thiếu.
