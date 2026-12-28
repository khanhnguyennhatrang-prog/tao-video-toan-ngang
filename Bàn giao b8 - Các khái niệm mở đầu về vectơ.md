# Bàn giao b8 - Các khái niệm mở đầu về vectơ

Ngày 28/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Mở phiên mới
Gửi PPTX hoặc đề và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 8: Các khái niệm mở đầu về vectơ, theo PPT 20 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm chuyển cảnh, dừng 2 giây trước lời giải.

| Phần | Slide | Nội dung | Run | Dung lượng |
|---|---|---|---|---|
| 1 (`vecto_p1`) | 1–11 | Khái niệm vectơ, cùng phương, cùng hướng, bằng nhau, vectơ-không, ba điểm thẳng hàng | 52301152897 | khoảng 21 MB |
| 2 (`vecto_p2`) | 12–20 | Luyện tập 3, lực đẩy Archimedes, hai ca nô, bài tập 4.1–4.5, trắc nghiệm, tổng kết | 52301156639 | khoảng 21 MB |

- Hai run đều thành công (mỗi run khoảng 11 phút), đã qua bước gửi Telegram. Video trong Artifacts giữ 14 ngày.
- Lời đọc đã được duyệt. Đã kiểm tra lại đáp án trên slide, không thấy lỗi.

## Khác với slide
- Slide không có gợi ý: các câu "Gợi ý" do Claude viết thêm, hiện trên màn hình.
- Chỗ slide ghi "Trả lời" được đọc là "Lời giải".
- Bài 4.3 và 4.4 tách thành hai màn hình cùng trang 16.
- Hình hai ca nô: nhãn "v_a", "v_b" được vẽ lại thành chỉ số dưới.
- Ở trang hai ca nô, hình chỉ hiện khi đọc lời giải.

## Tệp
- `bai_hoc/vecto.py` (lớp `Vecto1`, `Vecto2`), ảnh `bai_hoc/hinh_vecto/`.
- `bai_hoc/loi_doc_vecto_p1_toan10.md`, `loi_doc_vecto_p2_toan10.md`.
- Mục `vecto_p1`, `vecto_p2` trong `github/bai.json` và `dung_video.yml`.

## Skill và khung đã cập nhật
- `khung_ppt.py`: kí hiệu vectơ `⟨AB⟩`, chỉ số dưới `⟨v_a⟩`; thêm `bang_giai` (bảng có đáp án hiện sau); ô gốc của `so_do` rộng tối thiểu để mũi tên không bị hở.
- Bảng tra khung: thêm hai mục trên.
- Skill Manim: thêm các lưu ý về gợi ý, chữ "Trả lời", hình có sẵn đáp án, kí hiệu vectơ, số màn hình khi xem thử.

## Còn chờ
- Bạn xem và nghe hai video (Claude chưa xem bản video cuối và không nghe được âm thanh), nhất là cách đọc các chữ cái như "vectơ A B".
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Theo slide dặn dò, bài tiếp theo là Bài 9: Tổng và hiệu của hai vectơ.
- Việc của các bài trước xem trong `BAN_GIAO.md`.
