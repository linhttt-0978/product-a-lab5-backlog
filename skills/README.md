# skills/ — script dùng trong LAB-5

Agent (Claude Code) viết các script này. Chúng chạy bằng `gh` CLI đã đăng nhập, không chứa token hay key. Dữ liệu đầu vào (`backlog.json`, `push-map.json`, payload của skill SWP) nằm ở thư mục làm việc cục bộ, không đưa vào repo.

| Script | Việc | Ghi chú |
|---|---|---|
| `push_backlog.py` | Tạo epic / issue / sub-issue từ `backlog.json`, nối sub-issue, thêm vào Project, đặt Loại / Status / Phụ trách | Chạy lại an toàn: bỏ qua issue đã có (theo mã `[Exx-..]`) và sub-issue đã nối |
| `write_swp_hours.py` | Ghi field `SWP` (lấy `finalSWP` từ payload đã qua validate của `tkm:estimate-swp`) và `Giờ ước lượng` = SWP × 4 | Skill SWP chỉ đọc; đây là bước ghi riêng |
| `plan_sprints.py` | Xếp việc lá vào Sprint 1–6 (trần 100 SWP/sprint, theo thứ tự phụ thuộc giữa các epic) và đặt trạng thái giả lập cuối Sprint 1 | |
| `write_sprint_fields.py` | Ghi Iteration / Status lên Project; issue cha lấy trạng thái tổng hợp từ con | |
| `build_docs.py` | Sinh các bảng trong tài liệu và `images/burndown-sprint1.svg` từ cùng dữ liệu đã ghi lên Project | |
