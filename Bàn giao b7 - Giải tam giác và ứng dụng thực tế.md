# Bàn giao b7 - Giải tam giác và ứng dụng thực tế

Ngày 28/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Mở phiên mới
Gửi PPTX hoặc đề và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 7: Giải tam giác và ứng dụng thực tế, theo PPT 15 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm chuyển cảnh, dừng 2 giây trước lời giải.

| Phần | Slide | Nội dung | Run | Dung lượng |
|---|---|---|---|---|
| 1 (`gtg_p1`) | 1–8 | Mở đầu, giải tam giác, ba trường hợp, đo khoảng cách | 52297421437 | khoảng 16 MB |
| 2 (`gtg_p2`) | 9–15 | Bài tập 3.7–3.11, trắc nghiệm, tổng kết | 52297424743 | khoảng 18 MB |

- Hai run đều thành công, đã qua bước gửi Telegram. Video trong Artifacts giữ 14 ngày.
- Lời đọc đã được duyệt. Đáp số trên slide đã tính lại, đều đúng.

## Khác với slide
- Đề bài 3.10, 3.11: slide chỉ có lời giải, đề viết theo trí nhớ SGK. Hai bài tách thành hai màn hình cùng trang 12.
- Trang đo khoảng cách tới Tháp Rùa (trang 7) thêm ô đề bài và gợi ý.
- Thêm các câu "Gợi ý", lời chào và câu chuyển phần.
- Slide ghi "Bài 7" nhưng dòng nguồn ghi "SGK Bài 6 (mục 3 và bài tập)". Video giữ "Bài 7" theo slide.

## Tệp
- `bai_hoc/gtg.py` (lớp `GTG1`, `GTG2`), ảnh `bai_hoc/hinh_gtg/`.
- `bai_hoc/loi_doc_gtg_p1_toan10.md`, `loi_doc_gtg_p2_toan10.md`.
- Mục `gtg_p1`, `gtg_p2` trong `github/bai.json` và `dung_video.yml`.

## Skill và khung đã cập nhật
- `khung_ppt.py`: trắc nghiệm tự thu chữ khi đề hoặc phương án dài.
- Bảng tra khung: sửa hướng dẫn số slide của `xem_thu.py`; thêm bố cục mẫu và các lỗi chữ không được báo.
- Skill Manim: cách xử lí slide thiếu đề, cách chờ và đọc nhật ký workflow.

## Sửa ngày 29/12
- Phân số hiển thị tử trên mẫu, căn có gạch ngang (khi gộp vào `main` đã đổi sang cú pháp chung của khung: `{f:tử|mẫu}`, `{c:…}`; video đã gửi dựng trước khi đổi). Lời đọc không đổi.
- Hai video được dựng lại và gửi Telegram (run 52478281775, 52478285541), đã gộp vào `main`. Dùng bản mới, bỏ bản ngày 28/12.
- Góc trong Bài 7 vẫn viết "A = 60°", chưa có mũ góc như quy ước mới trên `main` (`{^:A}`).

## Quy ước thêm ngày 29/12 (cho video mới)
- Tên góc luôn có mũ trên đầu (Â, B̂): viết `{^:A}`. Đã ghi vào skill Manim và bảng tra khung.
- Lúc đầu người dùng chọn không sửa video Bài 7, sau đó đổi ý: đã thêm mũ góc vào `gtg.py` và dựng lại cả hai video ngày 29/12 (tiêu đề ghi "bản góc có mũ"). Dùng bản này.

## Còn chờ
- Bạn xem và nghe hai video (Claude không nghe được âm thanh), nhất là cách đọc "S bảy mươi độ E" và số đo độ, phút.
- Đối chiếu đề 3.10, 3.11 với SGK trang 43.
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Theo slide dặn dò, bài tiếp theo là Ôn tập chương III (bài tập cuối chương III).
- Việc của các bài trước xem trong `BAN_GIAO.md`.
