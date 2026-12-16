# Task breakdown — từ spec LAB-4 tới backlog trên GitHub Project

## 1. Nguyên tắc tách việc

**Ba cấp và cách dùng trên Project.** Dùng quan hệ cha – con có sẵn của GitHub Issues (sub-issues) và field `Loại` trên Project.

| Cấp | Một item là | Field `Loại` | Cách dùng |
|---|---|---|---|
| Epic | Một nhóm nghiệp vụ, ứng với một folder feature hoặc một nhóm tài liệu chung của spec LAB-4 (10 epic) | Epic | Không chấm trực tiếp. SWP và giờ = tổng các con. Không gắn Iteration vì epic trải nhiều sprint. Nhãn `epic`. |
| Issue | Một chức năng giao được: một hàm nghiệp vụ `op_*` kèm API, hoặc một màn hình, hoặc một bộ test | Issue | Nếu chỉ một người làm trong ≤ 10 SWP thì để là việc lá. Nếu nhiều vai hoặc lớn hơn thì tách sub-issue. |
| Sub-issue | Một việc của **một vai** (BE / FE / QA / DevOps / FS), khoảng ≤ 10 SWP (≤ 40 giờ, khoảng 1 tuần) | Sub-issue | Đơn vị chấm SWP, gắn Iteration, Status và người phụ trách. |

**Độ mịn.** Mỗi việc lá phải: (1) do một vai làm; (2) có "Done khi" kiểm được, lấy từ dòng "Done khi" của FUNC / TECH / SPEC LAB-4; (3) nhỏ hơn một sprint. Kết quả có 140 việc lá, việc lớn nhất 10 SWP (#95 (E06-01.1)).

**Việc "Làm rõ".** Khi spec còn hở mà ảnh hưởng tới code, mình tạo một việc lá tên "Làm rõ: …" (nhãn `lam-ro`, phụ trách PL) đặt trong epic liên quan. Việc code nào phụ thuộc thì ghi "Phụ thuộc" trong body. Tổng cộng có 10 việc Làm rõ, tất cả xếp vào Sprint 1 để có câu trả lời sớm.

**Definition of Done của một việc lá:**

1. Đạt mọi điều trong mục **Done khi** của issue (lấy từ spec LAB-4).
2. Có test: unit test cho logic; test tích hợp trên Supabase local cho hàm `op_*`.
3. Đã review code và merge vào `main`; CI xanh (migration, test, secret scan).
4. Nếu đổi hợp đồng API hoặc mã lỗi thì cập nhật api-list / error-codes.
5. Việc "Làm rõ" xong khi có câu trả lời của khách và đã ghi vào spec hoặc PREMISE.

**Nội dung mỗi issue.** Body có bảng thuộc tính (Mã, Loại, Thuộc, Spec LAB-4, Vai trò, So với prototype LAB-2, Phụ thuộc) và bốn mục: Mục tiêu · Phạm vi · Done khi · Ghi chú. Mọi nội dung đều tự viết, không chép RFP. Nhãn dùng: `role:*`, `type:*`, `prototype:modify` / `prototype:new`, `rang-buoc:完納奨励金`, `rang-buoc:nghiep-vu-nhat`, `lam-ro`.

**Field trên Project:** Status (Todo / In Progress / In Review / Blocked / Done), Iteration (Sprint 1–6, 2 tuần), Phụ trách (giả định) theo vai, SWP (đã duyệt bằng skill), Giờ ước lượng, Loại.

## 2. Spec → issue

| Spec (LAB-4) | Epic | Issue / sub-issue | Phần spec chưa thành issue và vì sao |
|---|---|---|---|
| PA_SYSTEM_DESIGN | #1 E01, #28 E02, #51 E03, #64 E04, #82 E05, #93 E06, #116 E07, #166 E09, #180 E10 | 34 mục: #2, #7, #9, #10, #11, #14, #15, #20, #21, #22, #23, #24, #27, #41 … (+20) | DR / diễn tập restore PITR, giám sát ngoài health (N9), EV6 kho lạnh, test tương thích trình duyệt và security test (N11, N12): việc vận hành / kế hoạch test riêng, không có Done khi trong spec. |
| api-conventions + error-codes | #1 E01, #51 E03, #82 E05, #93 E06, #116 E07, #166 E09 | 26 mục: #2, #3, #4, #5, #6, #7, #9, #11, #13, #18, #21, #22, #24, #27 … (+12) | — |
| api-list (57 API ID) | #1 E01, #82 E05, #116 E07 | 15 mục: #11, #12, #14, #16, #18, #19, #21, #22, #23, #24, #25, #26, #92, #138 … (+1) | API_AUD_01 giữ nguyên hợp đồng prototype; API_LOT_06 điều chỉnh lô ngoài phạm vi LAB-4 (D12); thông báo / notify-dispatch chờ Q17. |
| ADR-001…009 | #1 E01, #28 E02, #51 E03, #64 E04, #82 E05, #93 E06, #116 E07, #151 E08, #166 E09 | 43 mục: #7, #8, #9, #11, #13, #14, #15, #16, #17, #19, #20, #29, #30, #50 … (+29) | ADR-009 §5 EV6 (chuyển ảnh > 3 năm sang kho lạnh): nơi lưu chưa chốt, là runbook. |
| PARTY_QUALIFICATION_FUNC (FUNC-PA-001) | #28 E02 | 11 mục: #31, #33, #34, #35, #36, #37, #38, #39, #40, #41, #43 | — |
| QUALIFICATION_LIFECYCLE_TECH (TECH-PA-001) | #28 E02, #180 E10 | 13 mục: #29, #31, #32, #33, #34, #36, #37, #40, #41, #43, #49, #50, #188 | — |
| PA_PARTY_DETAIL_SPEC | #1 E01, #28 E02 | 6 mục: #26, #44, #45, #46, #47, #48 | — |
| LOT_INTAKE_FUNC (FUNC-PA-002) | #28 E02, #51 E03, #166 E09 | 15 mục: #50, #52, #54, #55, #56, #57, #59, #60, #61, #63, #170, #171, #172, #178 … (+1) | F-011 điều chỉnh lô (LOT-05, op_lot_adjust): LAB-4 chỉ giữ ID (D12). |
| PA_LOT_INTAKE_SPEC, PA_LOT_EVALUATE_SPEC | #51 E03, #166 E09 | 5 mục: #55, #58, #59, #62, #170 | — |
| TRADING_FUNC (FUNC-PA-003) | #1 E01, #64 E04 | 11 mục: #3, #4, #66, #67, #68, #69, #70, #71, #72, #73, #74 | — |
| TRADE_ENTRY_APPROVAL_TECH (TECH-PA-002) | #1 E01, #51 E03, #64 E04, #116 E07, #180 E10 | 16 mục: #4, #52, #54, #66, #67, #68, #69, #70, #71, #73, #76, #80, #81, #118 … (+2) | — |
| PA_TRADE_ENTRY, PA_AUCTION_RESULT, PA_TRADE_APPROVAL | #28 E02, #64 E04 | 5 mục: #42, #75, #76, #77, #78 | — |
| DELIVERY_FUNC (FUNC-PA-004) | #82 E05, #166 E09 | 9 mục: #83, #84, #85, #86, #87, #88, #92, #173, #175 | — |
| PA_DELIVERY_RECORD_SPEC | #82 E05, #166 E09 | 9 mục: #89, #90, #91, #92, #173, #174, #176, #177, #178 | — |
| SETTLEMENT_FUNC (FUNC-PA-005) | #93 E06 | 13 mục: #94, #96, #97, #98, #99, #100, #102, #103, #104, #105, #106, #107, #108 | F-026 tranh chấp (STL-05/06): FUNC ghi N/A ở LAB-4, không có API / bảng / Done khi. Báo cáo R02–R12 chưa có spec. |
| DAY_LOCK_CORRECTION_TECH (TECH-PA-003) | #1 E01, #93 E06, #116 E07, #166 E09, #180 E10 | 22 mục: #13, #17, #19, #27, #94, #95, #96, #97, #98, #100, #101, #102, #103, #104 … (+8) | — |
| PA_DAY_LOCK_SPEC, PA_CORRECTION_SPEC | #1 E01, #64 E04, #93 E06, #166 E09 | 11 mục: #26, #79, #101, #109, #110, #111, #112, #113, #114, #176, #177 | — |
| INCENTIVE_FUNC (FUNC-PA-006) | #116 E07, #151 E08 | 28 mục: #117, #119, #120, #123, #126, #128, #131, #132, #133, #134, #137, #138, #139, #140 … (+14) | — |
| INCENTIVE_RULE_VERSION_TECH (TECH-PA-004) | #116 E07, #151 E08, #180 E10 | 35 mục: #117, #118, #119, #121, #123, #124, #125, #126, #127, #128, #129, #130, #131, #132 … (+21) | — |
| PA_INCENTIVE_CALC_SPEC, PA_RULE_VERSION_SPEC | #1 E01, #116 E07, #151 E08 | 11 mục: #26, #135, #142, #143, #144, #145, #146, #162, #163, #164, #165 | — |
| 7 tài liệu API (BM-52) | #28 E02, #64 E04, #93 E06, #116 E07, #151 E08 | 13 mục: #32, #36, #66, #68, #69, #72, #97, #98, #102, #104, #137, #158, #159 | — |
| PA_DB (28 bảng) | #1 E01, #28 E02, #51 E03, #64 E04, #82 E05, #93 E06, #116 E07, #151 E08, #180 E10 | 42 mục: #2, #7, #8, #9, #11, #12, #16, #17, #18, #20, #24, #27, #29, #30 … (+28) | PA_DB §6: không viết script ánh xạ dữ liệu demo prototype → schema mới (production = schema mới + seed lại). |

Phạm vi ngoài backlog (không thuộc spec LAB-4 hoặc không phải việc phát triển): báo cáo R02–R12 trừ RPT-07; thông báo email EV3 (chờ chọn dịch vụ email, Q17); màn hình đăng nhập / MFA CMN-01..03 (dùng mẫu chung của công ty); ADM-04, ADM-05, ADM-07; migration dữ liệu thật từ hệ thống cũ, UAT, đào tạo; SCOPE-OUT-01..06 và các mục upsale của LAB-3.

## 3. Item có ràng buộc đặc thù — 完納奨励金

Đề bài yêu cầu tách logic 完納奨励金 thành nhiều task. Epic #116 (E07) có 14 issue và 28 việc lá, tổng 86 SWP. Mỗi issue ứng với **một biến hoặc một bước** của TECH-PA-004 §4.5-4.10, để khi khách đổi một quy tắc thì chỉ một issue phải sửa, và mỗi issue có test vector riêng.

| Ràng buộc | Issue | Vì sao tách riêng |
|---|---|---|
| 完納奨励金 — E07-01 | #117 Hạn thanh toán và ghi thanh toán (F-027) → #118, #119, #120, #121 (11 SWP) | Hạn thanh toán là đầu vào của 'đúng hạn'; quy tắc ngày nghỉ còn chờ khách nên tách để đổi một chỗ. |
| 完納奨励金 — E07-02 | #122 Migration incentive_runs / incentive_results (通常 · 差分, rate_ppm, append-only) (5 SWP) | Bảng kết quả append-only (通常 / 差分) là nền cho mọi bước sau; migration riêng để review schema trước khi viết logic. |
| 完納奨励金 — E07-03 | #123 Xác định đúng hạn từng giao dịch (on_time / overdue / unpaid, không ân hạn) (3 SWP) | Biến 'đúng hạn' (on_time / overdue / unpaid, không ân hạn) — một quy tắc, test độc lập. |
| 完納奨励金 — E07-04 | #124 Tiền đủ điều kiện từ giá trị hiệu lực ledger (v_trade_effective) (3 SWP) | Biến 'tiền đủ điều kiện' lấy từ giá trị hiệu lực sau đính chính — sai ở đây làm sai mọi kỳ. |
| 完納奨励金 — E07-05 | #125 Chọn bậc 完納率 từ incentive_rate_table {min_ratio, rate} (số nguyên ppm) (2 SWP) | Biến 'bậc 完納率' từ bảng tỷ lệ của version — đổi bảng không đụng công thức. |
| 完納奨励金 — E07-06 | #126 Công thức BR-INC-01: floor(eligible × rate_ppm × 110 / (10^6 × 100)) bằng BigInt (1 SWP) | Công thức làm tròn (floor, BigInt, hệ số 110/100) có test vector riêng; tách để soát số học. |
| 完納奨励金 — E07-07 | #127 Version cho lần chạy = rule_version_at(ngày cuối kỳ), lưu rule_version_id (3 SWP) | Chọn version theo ngày cuối kỳ — quy tắc thời điểm, khác với version của hạn thanh toán. |
| 完納奨励金 — E07-08 | #128 Guard chạy kỳ (API_INC_03) → #129, #130 (8 SWP) | Guard chạy kỳ (thứ tự kiểm, mã lỗi) — hai tài liệu LAB-4 ghi thứ tự khác nhau nên tách để chốt. |
| 完納奨励金 — E07-09 | #131 computePartyPeriod: gộp theo người mua → dòng 通常 (dùng chung cho 差分) (3 SWP) | Gộp theo người mua ra dòng 通常; dùng chung cho 差分 nên là hàm riêng. |
| 完納奨励金 — E07-10 | #132 Dòng 差分 cho kỳ đã chạy (D1, AS-L4-10) → #133, #134, #135, #136 (12 SWP) | 差分 kỳ trước: chọn ứng viên, tính lại theo version gốc, số âm — rủi ro cao nhất, còn 2 câu hỏi khách. |
| 完納奨励金 — E07-11 | #137 op_incentive_run + API_INC_03: ghi run + 通常 + 差分 trong một transaction (6 SWP) | Ghi run + 通常 + 差分 trong một transaction — phần giao dịch DB tách khỏi logic tính. |
| 完納奨励金 — E07-12 | #138 API đọc kết quả thưởng (API_INC_04, API_INC_08, API_INC_09) → #139, #140, #141, #142 (8 SWP) | API đọc / xuất CSV kết quả — quyền API_INC_08 còn mâu thuẫn. |
| 完納奨励金 — E07-13 | #143 Màn hình PA_INCENTIVE_CALC (INC-02, INC-03) → #144, #145, #146 (8 SWP) | Màn hình PA_INCENTIVE_CALC chia theo khung (chạy, chi tiết 通常, chi tiết 差分). |
| 完納奨励金 — E07-14 | #147 Test vectors thưởng (TECH-PA-004 §4.10) → #148, #149, #150 (13 SWP) | Test vector tách theo tầng (công thức, 差分, guard) để chứng minh từng biến đúng. |

## 4. Chỗ hở / mâu thuẫn của spec LAB-4

Tìm thấy khi tách việc: 26 chỗ. "GD-xx" là dòng giả định trong [PREMISE.md](PREMISE.md#2-giả-định-thêm).

| Spec | Chỗ hở / mâu thuẫn | Xử lý |
|---|---|---|
| TECH-PA-003 §4.3 Detail 4(b), §5 Q10; SPEC PA_DAY_LOCK §6.5 Q4 (B-7); SPEC PA_DELIVERY_RECORD §6.5 Q7 | Blocker khoá ngày 'lần giao đã ghi mà chưa đối soát' (PA_LOCK_BLOCKED_DELIVERY) không có nguồn dữ liệu phía server: mục đồng bộ bị từ chối chỉ nằm trên thiết bị (api-conventions §4), không có bảng / API ID. | Tạo issue làm rõ (#177 E09-04.1); tạm làm theo giả định ghi ở PREMISE GD-01. |
| TECH-PA-004 §5 Q6, Q8; SPEC PA_INCENTIVE_CALC §6 Q7; PA_DB §4.22 ('có thể âm'); Q25 | 差分 âm (減額) chỉ được ghi số âm; chưa quy định cấn trừ, hiển thị trong 精算, hay xử lý khi tổng thưởng của người mua âm. | Tạo issue làm rõ (#135 E07-10.3); tạm làm theo giả định ghi ở PREMISE GD-02. |
| TECH-PA-001 §5 Q6; D6; AS-L4-13 | Bản 更新申請 được duyệt sau khi bản cũ đã 失効 tạo khoảng gián đoạn quyền mua từ valid_to+1 tới ngày duyệt; spec để 'tạm'. | Tạo issue làm rõ (#49 E02-06); tạm làm theo giả định ghi ở PREMISE GD-03. |
| api-list API_INC_08 vs PL-decisions (bảng API bổ sung) và FUNC-PA-006 §2.7; SPEC PA_INCENTIVE_CALC §6 Q2 | Quyền API_INC_08 mâu thuẫn: api-list ghi 'incentive.run hoặc incentive.view', PL-decisions và FUNC ghi chỉ incentive.run; SPEC Q2 còn mở. | Tạo issue làm rõ (#142 E07-12.4); tạm làm theo giả định ghi ở PREMISE GD-04. |
| TECH-PA-004 §4.7 Detail 1 vs TECH-PA-003 §4.7 Detail 5; PA_DB §4.27 (idx_ledger_buyer_posted 'tính thưởng theo kỳ') | Mâu thuẫn phạm vi dữ liệu của kỳ thưởng: TECH-PA-004 lấy giao dịch có trades.business_date trong kỳ + giá trị hiệu lực; TECH-PA-003 nói lấy ledger có posted_business_date thuộc kỳ. Hai cách cho kết quả khác nhau khi đính chính ghi sổ sang tháng sau. | Tạo issue làm rõ (#136 E07-10.4); tạm làm theo giả định ghi ở PREMISE GD-05. |
| TECH-PA-004 §4.8 Detail 3; PA_DB §4.22 (delta_sources chỉ type correction / payment); TECH-PA-003 §4.4 Detail 2(b), §4.7 Detail 6 | Ứng viên 差分 chỉ gồm ledger reverse/delta (nguồn đính chính) và payments.recorded_at. Khi mở khoá một ngày của kỳ đã chạy rồi 取消 giao dịch 確定 (ledger reverse source=cancel, không correction_id) hoặc duyệt giao dịch mới (ledger original), thay đổi không được bắt; delta_sources cũng không có type phù hợp. | Tạo issue làm rõ (#136 E07-10.4); tạm làm theo giả định ghi ở PREMISE GD-06. |
| TECH-PA-002 §5 OI-5; TECH-PA-004 §5 Q3; Q15 | Hạn thanh toán rơi vào 休市日 giữ ngày lịch hay dời sang ngày họp chợ kế tiếp — chưa chốt, ảnh hưởng xác định đúng hạn. | Tạo issue làm rõ (#121 E07-01.4); tạm làm theo giả định ghi ở PREMISE GD-07. |
| TECH-PA-002 §5 OI-9; PREMISE PR-09; ADR-002 §5 | Chưa rõ trade.approve (ROLE-003) có bắt AAL2 không; PR-09 nói 'role duyệt' nhưng danh sách AAL2 chỉ ROLE-005..008. | Tạo issue làm rõ (#81 E04-08); tạm làm theo giả định ghi ở PREMISE GD-08. |
| SPEC PA_DELIVERY_RECORD §6.5 Q2; FUNC-PA-004 §2.7; F-021 | F-021 cần ROLE-005/008/009 xem giao hàng nhưng API_DLV_01/02 chỉ cho delivery.record. | Tạo issue làm rõ (#92 E05-06); tạm làm theo giả định ghi ở PREMISE GD-09. |
| TECH-PA-001 §5 Q3; ADR-006 §5; FUNC-PA-002 §2.2 | ADR-006 coi '卸売業者 không còn hợp lệ' là xung đột khi đồng bộ lô, nhưng op_lot_receive chỉ kiểm party_type, không kiểm 市場登録 còn 有効; không có mã lỗi tương ứng. | Tạo issue làm rõ (#50 E02-07); tạm làm theo giả định ghi ở PREMISE GD-10. |
| PREMISE PR-09; ADR-002 §5; PA_SYSTEM_DESIGN §1 (ranh giới: không spec màn hình đăng nhập / MFA) | Bắt AAL2 cho ROLE-005..008 nhưng không có spec màn hình đăng ký / xác minh TOTP; bật E01-04.2 trước khi có màn hình sẽ khoá các role này. | Tạo issue làm rõ (#15 E01-04.4); tạm làm theo giả định ghi ở PREMISE GD-11. |
| api-list API_CMN_02 (quyền: trade.approve / day.unlock.approve / correction.approve); SPEC PA_PARTY_DETAIL §3, PA_RULE_VERSION §3 (vào từ CMN-06) | Hộp chờ duyệt CMN-06 được hai màn hình dẫn làm lối vào cho hồ sơ tư cách và version quy tắc, nhưng API_CMN_02 không liệt kê party.approve / rule.approve. | Giả định — PREMISE GD-12 (issue #26). |
| api-list API_SYS_01 ('hết hạn tư cách, chuyển ngày, gửi email') vs PA_SYSTEM_DESIGN §3.1, §5.1 (EV1, EV2 chạy bằng pg_cron; Vercel Cron chỉ gửi lại email) | Hai tài liệu khác nhau về cơ chế chạy job hết hạn tư cách và chuyển ngày. | Giả định — PREMISE GD-13 (issue #22). |
| TECH-PA-004 §5 Q9 (trạng thái 'hở') vs PA_DB §5.5, §5.6 trg_rule_version_immutable | TECH-PA-004 còn ghi trigger chưa cho phép rút version; PA_DB đã thêm ngoại lệ 承認済 → 却下 khi effective_from > ngày hiện tại. Tài liệu chưa đồng bộ. | Giả định — PREMISE GD-14 (issue #153). |
| TECH-PA-004 §4.6 (PA_PERIOD_ORDER 'mã mới', câu có tham số {periods}), §5 Q10 vs error-codes (đã có PA_PERIOD_ORDER, câu không tham số) | Mã đã có trong catalog nhưng câu thông báo khác TECH (thiếu danh sách kỳ chưa chạy); TECH Q10 chưa đóng. | Giả định — PREMISE GD-15 (issue #129). |
| PA_SYSTEM_DESIGN §3.3 (f) vs TECH-PA-004 §4.6 bảng Error / §2.3 sequence | Thứ tự guard khác nhau giữa system design (chưa kết thúc → chưa khoá → đã chạy) và TECH-PA-004 (chưa kết thúc → đã chạy → thứ tự → chưa khoá → due → version → dữ liệu); ảnh hưởng mã lỗi trả về khi nhiều điều kiện cùng sai. | Giả định — PREMISE GD-16 (issue #129). |
| TECH-PA-004 §5 Q2; SPEC PA_RULE_VERSION §6 Q2; ADR-003; Q28 | '4 lần / năm' là năm dương lịch hay năm tài chính, version khởi tạo có tính không — chờ khách. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Làm theo thiết kế: năm dương lịch, có tính version khởi tạo; đổi được bằng một chỗ đếm trong op_rule_version_decide. (issue #159). |
| PA_DB §4.21 (độ dài kỳ chờ Q14-4) | Độ dài kỳ thưởng (tháng) chưa được khách xác nhận. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Làm theo tháng (YYYY-MM) như mọi spec. (issue #129). |
| PA_SYSTEM_DESIGN §10 (bước 3 migration dữ liệu, downtime) vs PA_DB §6 ghi chú migration | System design mô tả migration dữ liệu ánh xạ trạng thái có downtime; PA_DB nói DB prototype chỉ có dữ liệu demo, production = schema mới + seed lại. | Giả định — PREMISE GD-17 (issue #182). |
| TECH-PA-003 §5 Q5 | Giảm số lượng bằng đính chính không trả số lượng về lô (hàng thiếu / trả lại xử lý ngoài hệ thống) — chờ khách. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Làm theo thiết kế tạm: không trả. (issue #104). |
| PA_DB §7 Q3; Q25, Q26 | Đính chính đổi số tiền sau khi đã ghi thanh toán: payments (khoá theo trade_id, một paid_date) không phản ánh số tiền mới; ảnh hưởng 'đúng hạn' và eligible. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Tạm thời: trạng thái thanh toán theo trade, số tiền theo giá trị hiệu lực ledger. (issue #136). |
| SPEC PA_DELIVERY_RECORD §6.5 Q4 | Có cần loại ngoại lệ riêng 「資格失効」 thay vì chỉ đổi 例外 + audit khi hoàn tất bị từ chối vì tư cách. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Giữ 6 loại theo D8 và CHECK DB. (issue #86). |
| TECH-PA-001 §5 Q2; SPEC PA_PARTY_DETAIL §6 Q3, Q4 | Kỳ hạn khi 再審査 từ 一時停止, cách gỡ tạm ngừng của 買出人, 解除 / 取消 một bước — đều 'tạm', chờ khách. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Làm theo bảng T01..T12 hiện tại; đổi bằng bảng chuyển. (issue #31). |
| TECH-PA-002 §5 OI-4; FIG-012 | 下書き của FIG-012 không lưu DB (form chưa gửi) — PL chưa xác nhận. | Giả định — PREMISE GD-18 (issue #76). |
| PREMISE AS-L4-09 / Q-L4-01, AS-L4-12 / Q-L4-02, AS-L4-11; PA_SYSTEM_DESIGN §11 Q9, Q10 | Bán tiếp lô của ngày đã khoá (持越し), không đính chính người mua, giao dở không chặn khoá — đều là giả định chờ khách. | Để mở: chờ khách trả lời, làm theo thiết kế hiện tại — Làm theo giả định; mỗi giả định có điểm đổi ghi trong PREMISE §3 (ví dụ thêm lại kiểm day_locks(lots.business_date) ở op_trade_enter). (issue #67). |
| PA_DB §7 Q1 | Nhiều cột thêm ngoài danh sách tên của writer-brief (ledger_entries.buyer_id/source, deliveries.business_date/client_ref…) chờ PL xác nhận đưa vào sổ tên chung. | Giả định — PREMISE GD-19 (issue #65). |
