---
name: tao-video-tu-html
description: Tạo video MP4 bài giảng từ file slide PowerPoint (.pptx) hoặc slide HTML bấm từng ý, có lời đọc khớp từng ý và tiếng động vui khi chuyển ý, chuyển trang. Dùng khi người dùng gửi file .pptx hoặc .html và muốn "làm video", "xuất MP4", "tạo video từ html", "làm video từ PowerPoint", "lồng tiếng slide", kể cả khi không nhắc tên skill.
---

# Tạo video từ slide HTML hoặc PowerPoint

Giao tiếp bằng tiếng Việt. Không dùng HyperFrames: slide loại này chạy theo phím bấm, `scripts/render.js`
tự bấm từng ý và chụp từng khung hình (1920×1080, 30 fps). Cần Node.js, Playwright, FFmpeg.

## File PowerPoint (.pptx)
Làm đúng bốn bước dưới, chỉ thay hai lệnh bằng `scripts/pptx_video.py` (cần python-pptx, LibreOffice, pdftoppm):

    python3 scripts/pptx_video.py BAI.pptx --kich-ban
    python3 scripts/pptx_video.py BAI.pptx --audio tts --out TEN-BAI.mp4

- Mỗi lần bấm chuột trong PowerPoint là một ý. Hiệu ứng bay, xoay không giữ được, thay bằng chuyển mờ; nói trước cho người dùng.
- `kich-ban.json` có ghi chú người nói (`notes`), dùng làm gợi ý khi soạn lời.
- Trước khi soạn lời, xem hình vài trang (`--audio khong --trang 3,16`, ảnh ở `_lam-viec/st`): kiểm tra font, công thức,
  và không ý nào bị lộ trước khi đến lượt.
- Ví dụ, bài tập: tự dừng 2 giây trước ý mở đầu bằng Lời giải, Giải, Trả lời, Đáp án. Lời giải không có chữ đó
  thì thêm `--dung 06_02,06_07`. Đoạn đề nên kết bằng gợi ý hoặc "các em hãy suy nghĩ".
  Slide hỏi rồi mới hiện đáp án (trắc nghiệm, đúng sai, vận dụng) thì ý đầu không có chữ đó: luôn thêm `--dung`
  cho ý hiện đáp án, ví dụ `--dung 21_01,22_01,23_01,24_01,25_01`, và ghi `[dừng]` ở đầu lời đoạn ấy.
- Tiếng động đoán theo chữ. Ô chỉ có ký hiệu (ví dụ ✕ trong bảng) thì ghi loại đúng vào `sua.json` rồi thêm
  `--am-thanh-rieng sua.json`, ví dụ `{"05_02": "dung", "05_03": "sai", "05_04": "khong"}`.
- File có hiệu ứng tự chạy (không bấm chuột) hoặc nhúng âm thanh: chưa hỗ trợ, báo cho người dùng.
- Slide có video nhúng (YouTube...): video không phát trong bản dựng. Người dùng gửi file clip thì dựng bình thường,
  rồi `python3 scripts/ghep_clip.py CLIP.mp4 --sau 17_01 --out TEN-BAI.mp4` (mã = ý ngay trước chỗ chiếu clip; lời đọc
  chỗ đó nên kết bằng "các em hãy xem video"). Chưa có clip thì nói rõ video bỏ qua phần này.

## 1. Đọc slide (HTML)
Không đọc cả file HTML (thường vài MB vì nhúng font và ảnh). Chạy:

    node scripts/render.js --html BAI.html --kich-ban

`kich-ban.json` cho biết chữ mới hiện ở từng ý (`SS_YY`). Nếu báo không dùng khung ENGINE, nói cho người dùng:
file kiểu khác phải chỉnh script trước. Chỉ mở file của người dùng gửi; script đã chặn truy cập mạng.

## 2. Soạn lời đọc và CHỜ DUYỆT
Đọc `references/cach-doc.md`. Viết `loi-doc.md`, mỗi đoạn một dòng `- **SS_YY:** lời đọc`, đủ mọi mã trong
`kich-ban.json`. Gửi file cho người dùng, rồi hỏi họ chọn nguồn giọng:

- **A. Giọng Vbee nhân bản của họ** (nói rõ số ký tự, sẽ trừ credit).
- **B. Họ tự thu âm** theo file MD rồi gửi lại.

Dừng và đợi câu trả lời. Giọng nhân bản là giọng của chính người đó và tốn credit của họ, nên mỗi bài đều phải
được đồng ý lại, kể cả khi lần trước đã dùng. Duyệt lời đọc chưa phải là cho phép dùng giọng. Không tự thay
bằng giọng có sẵn của Vbee trừ khi họ yêu cầu.

### A. Vbee (chỉ sau khi được cho phép)
- `list_voices` với `voice_ownership: "PERSONAL"` để lấy mã giọng. Nhiều giọng thì hỏi chọn giọng nào.
  Không thấy giọng nào thì báo lại và đề nghị cách B.
- Gọi `text_to_speech` từng đoạn (bỏ chữ `[dừng]` khỏi lời), theo đợt 15–18 gọi song song trong một lượt. Link sống khoảng 3 phút: tải ngay sau mỗi đợt thành
  `tts/SS_YY.mp3`. Link hết hạn thì gọi `get_speech_status` (miễn phí), đừng tạo lại vì bị trừ credit hai lần.
- Sau mỗi đợt, đối chiếu số file với số mã; đoạn trùng lời có thể dùng lại file.

### B. Người dùng tự thu âm
Nhận một trong hai kiểu:
- Mỗi ý một file, tên `SS_YY.m4a` (hoặc mp3, wav). Chắc chắn nhất.
- Mỗi trang một file, nghỉ khoảng 2 giây giữa các ý. Tách bằng
  `python3 scripts/tach_ghi_am.py trang04.m4a 5 4 tts` (5 = số đoạn của trang, 4 = số trang), rồi báo trang nào có cảnh báo.

Nhắc họ: phòng yên tĩnh, giữ khoảng cách mic đều, đọc đúng thứ tự. Thiếu đoạn nào thì liệt kê và xin bổ sung.

## 3. Dựng video (HTML)

    node scripts/render.js --html BAI.html --audio tts --out TEN-BAI.mp4

Chạy nền (khoảng 1–2 giây xử lý cho mỗi giây video). Tiếng động được tự tổng hợp nên không vướng bản quyền:

| Lúc | Tiếng |
|---|---|
| Sang trang | "vút" |
| Hiện ý thường | "pốp" |
| Hiện ĐÚNG | "ting" đi lên |
| Hiện SAI | hai nốt đi xuống |
| Hiện KHÔNG PHẢI | "tóc" |
| Hiện Đáp số | chuỗi chuông |

Giọng đọc bắt đầu sau tiếng động nên không bị đè. Người dùng muốn bỏ tiếng động: thêm `--khong-tieng-dong`.
Xem thử vài trang trước: thêm `--trang 1,4`.

## 4. Kiểm tra và bàn giao
Kiểm tra số trang, thời lượng, khung hình cuối mỗi trang (ghép thành một ảnh rồi xem). Bạn không nghe được
âm thanh, nên nói rõ điều đó và liệt kê các chỗ dễ đọc sai (công thức, tên riêng) để người dùng nghe lại.
Thấy lỗi chính tả hay kiến thức trên slide thì báo, không tự sửa.
Gửi MP4; nếu họ muốn đóng gói thì kèm lời đọc, thư mục `tts`, file slide gốc và `kich-ban.json`, kèm một tệp ghi lệnh dựng lại.
Đặt gói ngoài Git (thêm vào `.git/info/exclude`): giọng nhân bản không đưa lên kho công khai.
Nói rõ cho người dùng: video dựng trong phiên không tự vào Telegram. Chỉ luồng PPTX tải lên `main` (`dau_vao_slide/`)
mới gửi Telegram, và luồng đó dùng giọng AI, không dùng giọng nhân bản. Phiên đám mây bị thu hồi, nhắc họ tải gói về.
