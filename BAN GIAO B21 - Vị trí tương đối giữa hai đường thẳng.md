# Bàn giao B21 - Vị trí tương đối giữa hai đường thẳng

## Đã làm (30/12/2026)
- Video ngang 720p, giọng `ai_nam`, chữ chạy theo giọng đọc, nhạc nền, intro/chuyển/outro; hai phần: `vi_tri_p1` (trang 1–10), `vi_tri_p2` (trang 11–20).
- Mã cảnh `bai_hoc/vi_tri.py`, lời đọc `bai_hoc/loi_doc_vi_tri_p1_toan10.md`, `..._p2_...`, hình `bai_hoc/hinh_vi_tri/`, thumbnail `bai_hoc/thumbnail/vi_tri.png`.
- Người dùng đã duyệt lời đọc và thumbnail.
- Workflow thành công và gửi Telegram: phần 1 run 52736839860, phần 2 run 52736842798 (khoảng 12–14 phút, chạy song song).

## Khác slide
- Gợi ý là tự viết.
- HĐ4 (trang 12): slide chỉ có phần trả lời, ba câu hỏi a, b, c là tự viết. Trang 14: đề đọc lại từ trang 2.
- Trang 6, 9, 10, 13, 15, 16, 17 tách nhiều màn hình cùng số trang.
- `h3_de`, `h17_de`: hình lúc đọc đề, bỏ đáp án; `h11_sua`: vẽ lại nhãn góc bị hiện "α_Δ". Cả ba do `hinh_vi_tri/ve_lai.py` tạo, chạy lại sau mỗi lần `cat_hinh.py`. PPTX gốc không nằm trong kho.

## Còn lại
- Mới soát ảnh bản dựng thử, chưa xem và nghe video hoàn chỉnh. Chờ người dùng xem.
- Đã gộp vào `main` (30/12/2026).

## Đã bổ sung vào skill `video-toan-co-giong`
- `SKILL.md`: thời gian chạy workflow ở Bài 21; `chuyen` đếm theo số màn hình của `xem_thu.py`.
- `references/khung_ppt.md`: phân số có giá trị tuyệt đối; nhãn "α_Δ" trên hình cắt; lỗi `Ambiguous style`; ngắt tên bài ở trang bìa; toạ độ trên hình là đáp án.

## Ghi chú kỹ thuật
- Phân số có giá trị tuyệt đối ở tử: `bai_hoc/vi_tri.py` ngăn tử và mẫu bằng `¦` (vì `|` là dấu giá trị tuyệt đối).
