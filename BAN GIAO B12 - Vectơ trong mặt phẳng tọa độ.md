# BAN GIAO B12 - Vectơ trong mặt phẳng tọa độ

Ngày 29/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 12, theo PPT 20 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm thanh hiệu ứng, dừng 2 giây trước lời giải. Lời đọc đã được duyệt.

| Phần | Slide | Run | Dung lượng |
|---|---|---|---|
| 1 (`toa_do_p1`) | 1–9 | 52500833672 | khoảng 23 MB |
| 2 (`toa_do_p2`) | 10–20 | 52500836746 | khoảng 28 MB |

Hai run thành công, đã gửi Telegram.

## Khác với slide
- Câu "Gợi ý" do Claude viết thêm.
- Trang 3 và 7: mỗi trang tách hai màn hình, giữ số trang.
- HĐ2: đề đọc thêm toạ độ M, N theo hình. Bài 4.19: thêm câu "Gọi B là vị trí của tàu".
- Hình Ví dụ 2, Ví dụ 3, Luyện tập 2, 3, 4, bài 4.16, 4.19, 4.24: lúc đọc đề bỏ các nét đáp án.

## Tệp
- `bai_hoc/toa_do.py`, `bai_hoc/hinh_toa_do/` (bản `*_de.png`: xoá nét đáp án khỏi bản sao PPTX rồi `cat_hinh.py` lại).
- `bai_hoc/loi_doc_toa_do_p1_toan10.md`, `..._p2_toan10.md`.
- `khung_ppt.py`: thêm hệ hai phương trình `{h:dòng 1|dòng 2}`; in nghiêng `Ox`, `Oy`, `Oxy`, `kx`, `ky`, `xy`, `ı`, `ȷ`. Vectơ i, j viết `⟨ı⟩`, `⟨ȷ⟩` để dấu chấm không chạm mũi tên.

## Sau khi gửi video
- Người dùng yêu cầu nội dung trong bảng canh giữa ô. `khung_ppt.py` đã sửa, áp dụng từ video sau.
- **Người dùng không muốn dựng lại video Bài 12** (lượt 52508832177 đã huỷ trước khi dựng). Bảng bài 4.21 trong video phần 2 đã gửi vẫn canh trái.
- Skill cập nhật: bảng canh giữa; hệ phương trình có ngoặc nhọn; hình đề bỏ nét đáp án; thời gian dựng; không tự dựng lại video đã gửi.

## Mở phiên mới
Gửi PPTX và ghi: "Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho."

## Còn chờ
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, chưa xem bản cuối, không nghe được âm thanh).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Bài tiếp theo: Ôn tập chương 4.
