# tao-video-toan-ngang

Làm video toán **ngang (16:9)** bằng Manim, có giọng đọc, rồi gửi vào Telegram bằng GitHub Actions.

## Chạy một video
1. Vào tab **Actions** > **Dung video va gui Telegram** > **Run workflow**.
2. Chọn `video` (tên bài trong `github/bai.json`), `giong`, `chat_luong`, và `tieu_de` nếu muốn.
3. Chạy xong, video và lời đọc được gửi vào Telegram.

Mỗi lần chạy gửi một video vào Telegram.

## Thêm bài mới
1. Thêm mục vào `github/bai.json`.
2. Thêm tên bài vào `options` trong `.github/workflows/dung_video.yml`.
3. Đặt lời đọc `loi_doc_<bai>.md` và cảnh `<bai>.py` trong `bai_hoc/`.

Hướng dẫn chi tiết: `.claude/skills/video-toan-co-giong/SKILL.md`.
