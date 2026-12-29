# BAN GIAO B11 - Tích vô hướng của hai vectơ

Ngày 29/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 11, theo PPT 15 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm thanh hiệu ứng, dừng 2 giây trước lời giải. Lời đọc đã được duyệt.

| Phần | Slide | Run | Dung lượng |
|---|---|---|---|
| 1 (`tich_vo_huong_p1`) | 1–7 | 52491845426 | khoảng 15 MB |
| 2 (`tich_vo_huong_p2`) | 8–15 | 52491848184 | khoảng 19 MB |

Hai run thành công, đã gửi Telegram.

## Khác với slide
- Câu "Gợi ý" do Claude viết thêm.
- HĐ1: đề đọc thêm số đo đã cho theo hình (góc ACB 80°, góc CBD 30°).
- Dấu chấm tích vô hướng cách hai bên. Tên góc có mũ.
- Hình thùng hàng: xoá mẩu chữ thừa. Ví dụ 1, Luyện tập 1: phần đề che đường phụ và góc đáp án.

## Tệp
- `bai_hoc/tich_vo_huong.py`, `bai_hoc/hinh_tich_vo_huong/` (`h2.png`, `h10.png` đã sửa tay sau `cat_hinh.py`; bản `*_de.png` là hình chưa lộ đáp án).
- `bai_hoc/loi_doc_tich_vo_huong_p1_toan10.md`, `..._p2_toan10.md`.

## Sau khi dựng video
- Logo: giữ hình cũ, làm sạch viền và cho to hơn (cao 80 px thay vì 52 px) nên nét hơn, dùng từ video sau. **Hai video Bài 11 đã gửi vẫn là logo mờ.**
- Skill thêm: đầu phiên trộn `main`; dấu chấm tích vô hướng cách hai bên; lưu ý khi sửa hình; cách đặt tên bàn giao; logo.
- `khung_ppt.py`: in nghiêng đúng `bc`, `w`, `xx′`, `yy′`; `cos²` dùng font công thức.

## Mở phiên mới
Gửi PPTX và ghi: "Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho."

## Còn chờ
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, chưa xem bản cuối, không nghe được âm thanh).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Bài tiếp theo: Bài 12, Vectơ trong mặt phẳng toạ độ.
