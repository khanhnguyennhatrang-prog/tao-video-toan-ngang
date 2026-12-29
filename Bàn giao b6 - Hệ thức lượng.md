# Bàn giao b6 - Hệ thức lượng

Ngày 28/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Mở phiên mới
Gửi PPTX hoặc đề và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 6: Hệ thức lượng trong tam giác, theo PPT 16 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm chuyển cảnh, dừng 2 giây trước lời giải.

| Phần | Slide | Nội dung | Video đang dùng |
|---|---|---|---|
| 1 (`htl_p1`) | 1–8 | Mở đầu, định lí côsin, định lí sin | run 52294504367, tiêu đề "bản sửa hình" |
| 2 (`htl_p2`) | 9–16 | Diện tích, luyện tập, trắc nghiệm, tổng kết | run 52290503108 |

- Cả hai đã gửi Telegram. Bản phần 1 đầu tiên (run 52290499698) bị xén chữ A, B ở trang 5 và 8: xoá, không đăng.
- Lời đọc đã được duyệt. Số liệu trên slide đã tính lại, đều đúng.
- Thêm ngoài slide: các câu "Gợi ý", đề bài cho Vận dụng 1, câu hỏi dẫn HĐ2, lời chào và câu chuyển phần.

## Tệp
- `bai_hoc/htl.py` (lớp `HTL1`, `HTL2`), ảnh `bai_hoc/hinh_htl/`.
- `bai_hoc/loi_doc_htl_p1_toan10.md`, `loi_doc_htl_p2_toan10.md`.
- Mục `htl_p1`, `htl_p2` trong `github/bai.json` và `dung_video.yml`.

## Skill và khung đã cập nhật
- Phân rõ: "video ngang theo quy ước" dùng Manim, không quay thẳng slide.
- `khung_ppt.py`: thêm `hinh_o`, `so_do`; trắc nghiệm nhận "Đáp án"; cụm viết được "A|B".
- `cat_hinh.py`: tự bỏ lề trắng (tắt bằng `--giu-le`), nhận ô tên "Khung <số>".
- Skill Manim: lệnh cài trên phiên web, lệnh chạy workflow, soát lại mọi slide sau khi sửa hình, không hỏi lại giọng với bài theo PPT.

## Sửa ngày 29/12: phân số và dấu nhân
Phân số hiện hai tầng như PPT, bỏ dấu nhân trước sin, cos. Lời đọc giữ nguyên. Dựng lại cả hai phần (tiêu đề "bản phân số"); các bản trước xoá, không đăng.

Cùng ngày: thêm chỉ số dưới (S của IBC, ICA, IAB), mũ góc và căn có gạch trên như PPT. Đã dựng lại phần 2 (tiêu đề "bản chỉ số"); phần 1 cũng đã dựng lại (run 52473344438, tiêu đề "bản chỉ số"). Video đang dùng: hai bản "bản chỉ số", thay cho bảng ở trên.

## Còn chờ
- Bạn xem và nghe hai video (Claude không nghe được âm thanh).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Bài tiếp theo trên slide: Bài 7. Giải tam giác và ứng dụng thực tế.
- Việc của các bài trước xem trong `BAN_GIAO.md`.
