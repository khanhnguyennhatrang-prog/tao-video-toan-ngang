# Bàn giao B22 - Đường tròn trong mặt phẳng tọa độ

## Đã làm (30/12/2026)
- Video ngang 720p, giọng `ai_nam`, chữ chạy theo giọng đọc, nhạc nền, intro/chuyển/outro; hai phần: `duong_tron_p1` (trang 1–8), `duong_tron_p2` (trang 9–17).
- Mã cảnh `bai_hoc/duong_tron.py`, lời đọc `bai_hoc/loi_doc_duong_tron_p1_toan10.md`, `..._p2_...`, hình `bai_hoc/hinh_duong_tron/`, thumbnail `bai_hoc/thumbnail/duong_tron.png`.
- Người dùng đã duyệt lời đọc và thumbnail.
- Workflow thành công: phần 1 run 52748579364, phần 2 run 52748581874 (khoảng 11 phút, chạy song song).

## Khác slide
- Gợi ý là tự viết (Luyện tập 2 dùng ô "Các bước nhận dạng" làm gợi ý).
- Trang 11 tách hai màn hình; đề đọc lại từ trang 2.
- Các tệp `h*_de.png`: hình lúc đọc đề, bỏ đáp án. Tạo bằng cách xoá shape theo id trên bản sao PPTX rồi chạy `cat_hinh.py`: trang 7 (112, 113, 122–125), 8 (118–120, 127, 128), 9 (112–116, 119), 10 (118–121), 14 (118–120), 15 (132–139). PPTX gốc không nằm trong kho.

## Còn lại
- Mới soát ảnh bản dựng thử, chưa xem và nghe video hoàn chỉnh. Chờ người dùng xem.
- Đã gộp vào `main` (30/12/2026) theo yêu cầu người dùng.

## Đã bổ sung vào skill `video-toan-co-giong`
- `scripts/kiem_cum.py`: kiểm mọi mốc chữ một lượt.
- `SKILL.md`: dấu giá trị tuyệt đối trong `[hiện|đọc]` viết `∣`; cách đọc x, b, c, R; thời gian workflow Bài 22.
- `references/khung_ppt.md`: xoá nhiều shape làm hình `_de`; `πx` đứng thẳng; thẻ gợi ý dưới bảng.
