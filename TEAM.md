# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** VuHuyHieu-2A202603979
- **Level/lớp:** L3B
- **Link repo nhóm:** 

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Vũ Huy Hiệu | 2A202603979 | Solo Lead (Infra, Data & Probe, Core Pipeline, Stress Test & QA) | Toàn bộ bài lab: geometry, probe/converter, token sweep, pipeline & overlay, phòng thủ injection, dữ liệu & báo cáo |

Nhóm 3 người: xoá dòng 4 ở đây, trong `submission/group_info.json` và trong mục 0 của `submission/report.md`. Chia phần Stress Test & QA cho 3 người và ghi rõ trong cột đóng góp.

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## VuHuyHieu-2A202603979

- Vai trò: Solo Lead (nhóm 1 người — đảm nhận toàn bộ 4 vai trò)
- Phần đã làm (file / commit): `src/lab25/geometry.py`, `src/lab25/probe.py`, `submission/converter.py`, `src/lab25/pipeline.py`, `src/lab25/prompts.py`, `src/lab25/sweep.py`, `src/lab25/overlay.py`, chuẩn bị dữ liệu & chạy toàn bộ pipeline.
- Điều đã hiểu được: Hiểu rõ quy trình Evidence-First cho Vision Agent (thăm dò quy ước toạ độ trước khi quy đổi, token-budget sweep tìm sweet spot `max_pixels`, kiểm tra nhất quán schema & bounding box, và phòng thủ Zero-Trust chống prompt injection trong ảnh).
- Khó khăn và cách xử lý: Không có quota Colab nên triển khai endpoint VLM cục bộ trên GPU RTX 4060 (8GB VRAM).
