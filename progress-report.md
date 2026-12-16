# Báo cáo tiến độ — Sprint 1

**Iteration:** Sprint 1 · **Thời gian giả lập:** 2027-01-04 (thứ Hai) → 2027-01-15 (thứ Sáu), 10 ngày làm việc
**Mục tiêu sprint:** dựng nền tảng chung (E01: migration, quy ước lỗi, quyền, lịch nghiệp vụ, cron) và lấy câu trả lời cho 10 câu hỏi "Làm rõ" trước khi code nghiệp vụ.
**Cam kết:** 29 việc lá · 99 SWP ≈ 396 giờ. **Kết quả:** xong 63 SWP (64%), mang sang Sprint 2 là 36 SWP.

> Dữ liệu là **giả lập** cho bài lab: chưa có code nào được viết thật. Trạng thái trên Project (Status, Iteration) và các issue đã đóng được đặt đúng theo bảng dưới.

## 1. Trạng thái cuối sprint

| Trạng thái | Số issue | Tổng SWP | Ghi chú |
|---|---|---|---|
| Done | 19 | 63 | Đã merge + đạt Done khi; 7 issue Làm rõ đã có câu trả lời của khách. Issue: #2, #4, #5, #6, #8, #9, #12, #17, #18, #19, #22, #25, #49, #50, #81, #92, #121, #135, #142 |
| In Review | 2 | 8 | Chờ review code (khung test CI, giám sát health). Issue: #10, #23 |
| In Progress | 3 | 15 | Job chuyển ngày, hộp chờ duyệt, file đính kèm — chuyển sang Sprint 2. Issue: #20, #26, #27 |
| Blocked | 4 | 10 | Chờ khách: TOTP (E01-04.4 chặn E01-04.2), phạm vi kỳ thưởng (E07-10.4), CMN-07 (E09-04.1). Issue: #13, #15, #136, #177 |
| Todo | 1 | 3 | E01-04.3 chưa bắt đầu (cần E01-04.2). Issue: #14 |
| **Tổng Sprint 1** | **29** | **99** | Cam kết 99 SWP ≈ 396 giờ |

## 2. Burndown

![Burndown Sprint 1](images/burndown-sprint1.svg)

| Ngày | Lý tưởng (SWP còn) | Thực tế (SWP còn) | Lệch | Việc xong trong ngày |
|---|---|---|---|---|
| 2027-01-04 (đầu ngày) | 99.0 | 99 | 0 | Cam kết sprint |
| 2027-01-04 | 89.1 | 99 | +9.9 | Kickoff, tạo Supabase staging / production; chưa xong việc nào |
| 2027-01-05 | 79.2 | 97 | +17.8 | E01-04.1 seed quyền (2) |
| 2027-01-06 | 69.3 | 92 | +22.7 | Khách trả lời 3 câu Làm rõ: E02-06, E07-01.4, E04-08 (5) |
| 2027-01-07 | 59.4 | 87 | +27.6 | E01-02.1 toApiError (3), E05-06 (2) |
| 2027-01-08 | 49.5 | 79 | +29.5 | E01-01 migration + pipeline (8) |
| 2027-01-11 | 39.6 | 73 | +33.4 | E01-02.2 route-utils (4), E02-07 (2) |
| 2027-01-12 | 29.7 | 65 | +35.3 | E01-03.1 migration bảo vệ dữ liệu (8) |
| 2027-01-13 | 19.8 | 53 | +33.2 | E01-05.1 lịch, E01-02.3 api-client, E01-06.1 cron (12) |
| 2027-01-14 | 9.9 | 44 | +34.1 | E01-03.2 audit + op_*, E01-07.1 /me, E07-10.3 (9) |
| 2027-01-15 | 0.0 | 36 | +36.0 | E01-05.2, E01-05.3, E07-12.4 (8); E01-04.4 vẫn chờ khách |

**Thực tế lệch so với lý tưởng ở đâu:**

1. **Ba ngày đầu chậm** (lệch +6 tới +8 SWP): ngày 1 dành cho dựng hai project Supabase và CI (#2 (E01-01)). Việc này 8 SWP nhưng chỉ tính là xong ở ngày 5, nên đường thực tế đi ngang ở đầu sprint. Bài học: việc nền tảng lớn nên tách nhỏ hơn để burndown phản ánh đúng tiến độ.
2. **Tuần 2 tăng tốc nhưng không đuổi kịp:** khi migration và khung lỗi đã có, BE làm song song được, ngày 8–10 xong 29 SWP. Lệch cuối sprint vẫn là +36 SWP.
3. **Phần còn lại không phải do làm chậm, mà do bị chặn và việc dở dang:** 10 SWP Blocked vì chờ khách (TOTP, phạm vi kỳ thưởng, CMN-07). 23 SWP đang làm dở hoặc chờ review (job chuyển ngày, hộp chờ duyệt, file đính kèm, khung test CI, health). 3 SWP chưa bắt đầu vì phụ thuộc việc bị chặn.
4. **Phân bố tải lệch:** E01 gần như toàn việc BE, nên BE-1 và BE-2 nhận khoảng 70% số SWP của sprint. FE-1 và FE-2 chỉ có #6 (E01-02.3). Nếu Sprint 2 vẫn xếp theo epic thì FE tiếp tục thiếu việc, xem rủi ro R3.

**Velocity đo được:** 63 SWP/sprint (so với 99 cam kết). Nếu bỏ phần bị chặn vì khách (10 SWP) thì đội làm được khoảng 70% số việc kiểm soát được. Sprint 2 sẽ cam kết **khoảng 75 SWP** thay vì 95. Hệ số 4 giờ/SWP giữ nguyên cho tới khi có giờ thực tế; nếu Sprint 2 tiếp tục ≈ 64% thì đổi sang khoảng 5–6 giờ/SWP.

## 3. Rủi ro trễ

| Rủi ro | Issue | Ảnh hưởng tới mốc nào | Hành động | Ai làm, khi nào |
|---|---|---|---|---|
| R1 — Khách chưa trả lời cách đăng ký TOTP, nên chưa bật được MFA AAL2 cho role duyệt | #15 (E01-04.4) → chặn #13 (E01-04.2), #14 (E01-04.3); ảnh hưởng E2E #185 (E10-02.1) | Hết Sprint 2 (2027-01-29): mọi API duyệt (E04, E06, E08) cần AAL2 trước khi test tích hợp | Gửi lại câu hỏi kèm 3 phương án và hạn trả lời; nếu tới hạn chưa có thì làm theo phương án dùng mẫu đăng nhập chung của công ty và giữ cờ tắt AAL2 ở staging | PL, gửi 2027-01-18; hạn khách trả lời 2027-01-22 |
| R2 — 36 SWP mang sang làm Sprint 2 quá tải (đã xếp 95 + 36 = 131 SWP, velocity đo được 63) | #20 (E01-05.4), #26 (E01-07.2), #27 (E01-07.3), #10 (E01-03.3), #23 (E01-06.2) và E02 / E08 của Sprint 2 | Mốc E02 tư cách xong cuối Sprint 2; kéo theo E04 giao dịch (Sprint 3–4) | Sprint planning 2: ưu tiên hoàn tất E01; dời màn hình PA_PARTY_DETAIL (#44 (E02-05)) và một phần E08 sang Sprint 3; cam kết ≈ 75 SWP | PL cùng cả đội, Sprint planning 2027-01-18 |
| R3 — FE thiếu việc ở Sprint 1–2, rồi dồn việc ở Sprint 4–6 (nhiều màn hình + offline) | Các màn hình E02-05, E06-05, E06-06, E07-13, E08-04 và E09 | Sprint 5–6 (mốc tích hợp 2027-03-26) | Cho FE làm sớm phần không phụ thuộc API: khung PWA #168 (E09-01.1) và mock màn hình theo spec; FE-2 hỗ trợ QA viết E2E | PL xếp lại ở Sprint planning 2 (2027-01-18); FE-1 / FE-2 bắt đầu từ Sprint 2 |
| R4 — Phạm vi dữ liệu kỳ thưởng chưa chốt (business_date hay posted_business_date) | #136 (E07-10.4) → #133 (E07-10.1), #134 (E07-10.2), #149 (E07-14.2) | Sprint 5 (E07 tính thưởng, 2027-03-01 → 03-12) và nghiệm thu AC5 | Đưa ví dụ số E4 / E7 cho khách chọn; trong lúc chờ, làm phần 通常 (E07-03 … E07-09) theo TECH-PA-004 | PL hỏi trong họp tuần 2027-01-20; BE-1 cập nhật test vector sau khi có trả lời |
| R5 — Khung test CI chưa merge (đang review) nên test tích hợp các hàm `op_*` của Sprint 2 bị chậm | #10 (E01-03.3) | Done khi của mọi issue E02 / E08 trong Sprint 2 (cần test tích hợp) | Ưu tiên review trong ngày đầu Sprint 2; chưa merge thì không bắt đầu issue `op_*` mới | QA-1 sửa theo review, BE-2 review; xong 2027-01-19 |
| R6 — CMN-07 và blocker khoá ngày (b) chưa có nguồn dữ liệu | #177 (E09-04.1) → #101 (E06-02.4), #178 (E09-04.2) | Sprint 4 (khoá ngày) và Sprint 6 (offline) | Khoá ngày chỉ kiểm blocker (a) cho tới khi chốt; nếu Sprint 3 vẫn chưa có trả lời thì đưa CMN-07 ra khỏi phase 1 | PL, quyết định ở Sprint review 3 (2027-02-12) |
