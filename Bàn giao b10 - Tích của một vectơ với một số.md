# Bàn giao b10 - Tích của một vectơ với một số

Ngày 28/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Mở phiên mới
Gửi PPTX hoặc đề và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 10, theo PPT 18 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm thanh hiệu ứng, dừng 2 giây trước lời giải.

| Phần | Slide | Run | Dung lượng |
|---|---|---|---|
| 1 (`tich_vecto_p1`) | 1–9 | 52309029328 | khoảng 23 MB |
| 2 (`tich_vecto_p2`) | 10–18 | 52309032678 | khoảng 20 MB |

Hai run thành công, đã gửi Telegram. Run phần 1 mất kết nối khi gửi (thử lại ít nhất hai lần, thêm khoảng 10 phút): **có thể bạn nhận trùng video phần 1**.

## Khác với slide
- Câu "Gợi ý" do Claude viết thêm.
- Ví dụ 1 và Ví dụ 2 đọc theo dạng "Chứng minh…".
- Luyện tập 1b viết lại thành "AM = (AM : AB)·AB" (có mũi tên vectơ).
- Sơ đồ tổng kết: thêm "A, B, C phân biệt" và "có số k" cho điều kiện thẳng hàng.
- Trục số HĐ2: "√(2)" sửa thành "√2".
- Hình che đáp án ở phần đề (mở đầu, HĐ1, Ví dụ 3, bài 4.13, 4.14, 4.15); hình đầy đủ hiện khi đọc lời giải.

## Tệp
- `bai_hoc/tich_vecto.py`, `bai_hoc/hinh_tich_vecto/` (bản `*_de.png` là hình chưa lộ đáp án).
- `bai_hoc/loi_doc_tich_vecto_p1_toan10.md`, `..._p2_toan10.md`.
- `github/bai.json`, `.github/workflows/dung_video.yml`: thêm `tich_vecto_p1`, `tich_vecto_p2`.

## Skill đã cập nhật
- `SKILL.md`: tạo hình `_de` khi hình vẽ sẵn đáp án; PDF mất chữ vectơ thì theo chữ trích từ PPTX; mẫu lớp tạm xem trạng thái đề; báo thời gian dự kiến khi chạy workflow.
- `references/khung_ppt.md`: tên thẻ sơ đồ 4 cột tối đa khoảng 18 chữ.

## Đổi font cho các bài sau (ngày 29/12/2026)
Theo PPT: tiêu đề chính Segoe UI, chữ Arial, công thức Cambria Math; video dùng Open Sans, Liberation Sans, Caladea. Chữ trong thẻ canh sát trên. Đã đưa vào `khung_ppt.py`, `SKILL.md`, `dung_video.yml`; soát bằng ảnh dựng thử Bài 10, chưa chạy trên GitHub. **Hai video Bài 10 đã gửi vẫn là kiểu cũ**, không dựng lại theo yêu cầu.

## Còn chờ
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, chưa xem bản cuối, không nghe được âm thanh).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Việc của các bài trước xem trong `BAN_GIAO.md`.
- Bài tiếp theo: Bài 11, Tích vô hướng của hai vectơ.
