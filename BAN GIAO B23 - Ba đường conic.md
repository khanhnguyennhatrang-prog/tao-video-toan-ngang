# Bàn giao B23 - Ba đường conic

## Đã làm (30/12/2026)
- Video ngang 720p, giọng `ai_nam`, chữ chạy theo giọng đọc, nhạc nền, intro/chuyển/outro; hai phần: `conic_p1` (trang 1–11), `conic_p2` (trang 12–23).
- Mã cảnh `bai_hoc/conic.py`, lời đọc `bai_hoc/loi_doc_conic_p1_toan10.md`, `..._p2_...`, hình `bai_hoc/hinh_conic/`, thumbnail `bai_hoc/thumbnail/conic.png`.
- Người dùng đã duyệt lời đọc và thumbnail.
- Workflow thành công: phần 1 run 52755702310, phần 2 run 52755705005 (21–24 phút, chạy song song, giọng tạo mới, khoảng 10 000 ký tự đọc mỗi phần).

## Khác slide
- Gợi ý là tự viết (Ví dụ 5 dùng gợi ý trên slide).
- Đề Bài 7.19–7.21 viết theo bảng đáp án (slide không ghi câu hỏi): cần đối chiếu SGK.
- Bài 7.24 thêm câu chọn hệ trục; lời đọc gương hypebol thêm "khi tia sáng phát ra từ một tiêu điểm".
- Trang 4, 9, 18, 19 tách hai màn hình.
- Hình: `ve_lai.py` sửa h6, h7 (nhãn trục đè số), tạo `h15_de` (bỏ Δ′), `h20_de` (bỏ toạ độ B). `h4a.png` cắt rộng từ PDF trang 4 (bỏ viền "Khung hình") để không xén đỉnh B, C; chạy lại `cat_hinh.py` sẽ ghi đè. PPTX gốc không nằm trong kho.

## Còn lại
- Mới soát ảnh bản dựng thử, chưa xem và nghe video hoàn chỉnh.
- Đã gộp vào `main` (30/12/2026) theo yêu cầu người dùng.

## Đã bổ sung vào skill `video-toan-co-giong`
- `SKILL.md`: hình thò ra ngoài "Khung hình", đếm ký tự đọc, sửa `bai.json` theo dòng, thời gian workflow Bài 23.
- `references/khung_ppt.md`: bảng tổng kết hiện theo ô, "A" đứng thẳng sau "Chọn", chỉ số dưới, nhãn trục đè số.
