# Bàn giao - Phụ đề, thumbnail, intro và outro (29/12/2026)

## Câu lệnh cho bài mới
Gửi PPTX và ghi: **"Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho"**.
Claude gửi lời đọc và thumbnail để duyệt, sau đó dựng video và gửi Telegram.

## Đã thêm vào mọi video mới
- **Phụ đề từng từ** (`github/phu_de.py`, `github/moc_tu.py`): mốc do giọng đọc trả về, từ đang đọc nền vàng, công thức
  viết `[chữ hiện|chữ đọc]` trong lời đọc. Slide thu còn 5/6, phụ đề ở dải dưới, không che bài giảng.
- **Thumbnail** (`github/thumbnail.py`): theo mẫu "Toán Thầy Nguyên", 1280×720, mỗi bài một tấm.
- **Intro, chuyển slide, outro** (`github/clip/`, `github/ghep_clip.py`): mỗi video một lần chuyển, giữa video hoặc sau
  màn hình khó.
- Bật trong `github/bai.json`: `"phu_de": true`, `"clip": true`, `"thumb"`, `"chuyen"` (không bắt buộc).

## Đã kiểm tra
- Chạy trọn chuỗi trong phiên trên 3 màn hình đầu Bài 15 (giọng nam thật, phụ đề, nhạc nền, intro, chuyển, outro).
- **Chưa** chạy trên GitHub Actions, chưa dựng trọn một bài, chưa nghe âm thanh (Claude không nghe được).

## Cần để ý ở bài kế tiếp
- Phụ đề khớp tiếng không, chỗ chèn đoạn chuyển, âm lượng intro và outro so với giọng đọc.
- Công thức trong phụ đề hiện đúng kí hiệu.
- Giọng thu âm hoặc Vbee chưa có phụ đề.
- Thời gian dựng lâu hơn trước vì thêm hai lượt mã hoá video.

## Lưu ý
- Kho công khai: ba đoạn phim trong `github/clip/` có ảnh chân dung, ai cũng tải được.
- Môi trường `tao-video-toan-ngang` (mạng có `speech.platform.bing.com`, `vbee.vn`) để thử giọng trong phiên.
- Video Bài 15 đã gửi giữ bản cũ, chưa có các phần mới. Muốn có thì yêu cầu dựng lại.
- Bài sau: Ôn tập chương 5.
