# tao-video-toan-ngang

Làm video toán **ngang (16:9)** bằng Manim, có giọng đọc, rồi gửi vào Telegram bằng GitHub Actions.

## Chạy một video
1. Vào tab **Actions** > **Dung video va gui Telegram** > **Run workflow**.
2. Chọn `video` (tên bài trong `github/bai.json`), `giong`, `chat_luong`, và `tieu_de` nếu muốn.
3. Chạy xong, video và lời đọc được gửi vào Telegram.

Mỗi lần chạy gửi một video vào Telegram.

Bài mới có phụ đề từng từ theo giọng AI, thumbnail, intro, đoạn chuyển slide và outro (`"phu_de"`, `"thumb"`, `"clip"`
trong `github/bai.json`).

## Thêm bài mới
1. Thêm mục vào `github/bai.json`.
2. Thêm tên bài vào `options` trong `.github/workflows/dung_video.yml`.
3. Đặt lời đọc `loi_doc_<bai>.md` và cảnh `<bai>.py` trong `bai_hoc/`.

Hướng dẫn chi tiết: `.claude/skills/video-toan-co-giong/SKILL.md`.

## Video từ slide (PPTX hoặc HTML)
Skill `.claude/skills/tao-video-tu-html/` quay thẳng slide thành video, hiện từng ý theo lần bấm, có lời đọc và tiếng động. Không cần viết cảnh Manim và không dùng GitHub Actions: gửi file `.pptx` hoặc `.html` trong phiên Claude và nói "làm video theo slide".

- Claude soạn lời đọc và chờ duyệt.
- Giọng: tự thu âm, hoặc giọng Vbee nhân bản (mỗi bài đều hỏi phép trước).
- Cần: python-pptx, LibreOffice, pdftoppm, FFmpeg; file HTML cần thêm Node.js và Playwright.

### Tự động trên GitHub (không cần Claude)
Tải `TEN.pptx` và lời đọc `TEN.md` vào `dau_vao_slide/` trên `main`: GitHub dựng video bằng giọng AI miễn phí và gửi Telegram. Cách viết: `dau_vao_slide/HUONG_DAN.txt`.
