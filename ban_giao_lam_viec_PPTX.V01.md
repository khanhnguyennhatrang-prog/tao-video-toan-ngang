# Bàn giao làm việc PPTX.V01

Ngày: 26/12/2026. Kho: `khanhnguyennhatrang-prog/tao-video-toan-ngang`.

## 1. Cách mở phiên mới

Mở phiên trên kho trên, gửi file PPTX (kèm file này nếu muốn) và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## 2. Yêu cầu của người dùng

- Trao đổi bằng tiếng Việt, câu ngắn. Quan tâm tiết kiệm token.
- Video ngang 16:9, dựng bằng Manim, giọng AI nam (`ai_nam`).
- Giữ hình ảnh tương ứng trong slide.
- **Mọi ví dụ và bài tập:** đọc đầy đủ đề → gợi ý hướng giải → **dừng 2 giây** → đọc lời giải. Không để lộ lời giải trước đó.
- Nhạc nền nhẹ, không vi phạm bản quyền.
- PPTX tương tự mẫu thì **tự lấy** `menh_de.py` ở nhánh `claude/gracious-archimedes-jjupd5`.

## 3. Đã làm trong phiên này

- Video **Toán 10, Bài 1: Mệnh đề** theo PPT 21 slide, 720p, giọng nam, 33,8 MB.
- [Lần chạy GitHub](https://github.com/khanhnguyennhatrang-prog/tao-video-toan-ngang/actions/runs/51916384335) thành công, bước gửi Telegram báo thành công.
- Người dùng nhận xét: "Tạm thời video này ổn".
- Video này làm **trước** khi có quy ước dừng 2 giây và nhạc nền. Không dựng lại.

## 4. Trạng thái kho

| Nội dung | `main` | Nhánh `claude/gracious-archimedes-jjupd5` |
|---|---|---|
| Quy ước video mới (trong skill) | Có | Có |
| Ghi nhớ lấy mẫu `menh_de.py` (trong skill) | Có | Có |
| Mã nhạc nền `github/nhac_nen.py` | Có | Có |
| `bai_hoc/menh_de.py` mẫu mới, lời đọc, ảnh | **Chưa** (chỉ có bản cũ) | Có |
| File bàn giao này | Chưa | Có |

- Người dùng chọn **chưa gộp** video Mệnh đề vào `main`.
- **Không xoá nhánh** `claude/gracious-archimedes-jjupd5`, vì mẫu nằm ở đó.

## 5. Các bước làm bài mới

1. Đọc `.claude/skills/video-toan-co-giong/SKILL.md`.
2. Lấy mẫu:

```bash
git fetch origin claude/gracious-archimedes-jjupd5
```

```bash
git show origin/claude/gracious-archimedes-jjupd5:bai_hoc/menh_de.py > bai_hoc/<bai_moi>.py
```

3. Trích chữ và ảnh từ PPTX, kiểm tra lại toán.
4. Viết `bai_hoc/loi_doc_<bai>.md`. Với ví dụ, bài tập: "đề + gợi ý" và "lời giải" là hai đoạn riêng.
5. Sửa các hàm slide trong mẫu. Mẫu đang để mỗi slide một đoạn, nên cần sửa vòng lặp `construct` để tách đoạn và nghỉ 2 giây.
6. Dựng thử bằng giọng câm (tạo `01.wav`, `02.wav`... và `moc.json`), soát bằng `ghep_khung.py`.
7. Thêm bài vào `github/bai.json` (`"giong": "giong_<bai>"`, `"nhac": true`), thêm tên vào `options` của `dung_video.yml`, tạo thư mục giọng có một tệp ghi chú.
8. Commit, đẩy lên nhánh của phiên, rồi chạy:

```bash
gh api -X POST repos/khanhnguyennhatrang-prog/tao-video-toan-ngang/actions/workflows/dung_video.yml/dispatches -f ref=<nhánh> -f 'inputs[video]=<bai>' -f 'inputs[giong]=ai_nam' -f 'inputs[chat_luong]=720p'
```

## 6. Lưu ý kỹ thuật

- Cài Manim trong venv. Trước đó cài `ffmpeg pkg-config libpango1.0-dev libcairo2-dev python3-dev fonts-dejavu` bằng apt.
- Dùng `Text` đã bọc `_khong_ngat`. `MarkupText` tự xuống dòng làm chữ đè.
- Giọng edge-tts chỉ chạy trên GitHub. Phiên Claude bị chặn trang giọng đọc; người dùng đã **từ chối** mở, đừng hỏi lại nếu người dùng không yêu cầu.
- Phiên Claude không tải được video từ Artifacts và không nghe được âm thanh.
- Tạo giọng đôi khi báo lỗi rồi tự thử lại; lần này bước giọng mất khoảng 20 phút.

## 7. Chưa kiểm tra

- Nhạc nền mới thử trộn trên bản giọng câm, **chưa ai nghe** và chưa chạy trên GitHub. Video đầu tiên cần nghe lại âm lượng.
- `video_tu_dong.yml` (tải tệp vào `dau_vao/`) chưa trộn nhạc và chưa theo quy ước mới.

## 8. Ghi chú về PPT Mệnh đề

- Slide 19: "The Laws of Think" phải là "The Laws of Thought" (video đã sửa).
- Slide 15, câu 1.1a: vẫn là mệnh đề, nhưng nay là mệnh đề sai.

## 9. Tiết kiệm token

- Mỗi bài một phiên mới.
- Gửi PPTX (PDF không tiết kiệm hơn đáng kể).
- Báo lỗi bằng số slide.
