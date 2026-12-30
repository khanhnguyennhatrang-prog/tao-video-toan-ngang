# Bàn giao (repo tao-video-toan-ngang) để làm tiếp ở cuộc trò chuyện mới

Cập nhật ngày 29/12/2026.

## Mở phiên mới
Mở phiên trên repo này, gửi đề hoặc PPTX và ghi, ví dụ:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Người dùng
- Trao đổi bằng tiếng Việt, câu ngắn, hay gửi ảnh màn hình khi cần hướng dẫn từng bước.
- Dạy toán; các bài gần đây là Toán 10 (sách Kết nối tri thức), trước đó có Toán 11 và 12.
- Giọng: tự tạo mp3, hoặc giọng AI. Bài theo PPT dùng `ai_nam`. Từng từ chối để Claude gọi công cụ Vbee.
- Phiên Claude không tải được giọng edge-tts; người dùng đã từ chối mở trang giọng đọc, đừng hỏi lại nếu họ không yêu cầu.
- Quan tâm tiết kiệm token.

## Quy trình
1. Người dùng gửi đề và lời giải, hoặc PPTX. Kiểm tra lại toán.
2. Viết `bai_hoc/loi_doc_<bai>.md`, gửi và **chờ duyệt** (không bỏ bước này, kể cả khi giọng miễn phí).
3. Người dùng chọn giọng: tự tạo, hoặc giọng AI.
4. Viết cảnh Manim, xem khung hình, thêm bài vào workflow, chạy workflow để gửi vào Telegram.
5. Gộp vào `main` khi người dùng đồng ý.

Chi tiết ở skill `.claude/skills/video-toan-co-giong/`. Những điều skill chưa ghi nằm dưới đây.

## Quy ước cho mọi video mới
- Công thức trên màn hình như PPT: phân số hai tầng `{f:tử|mẫu}` (hết chỗ mới gộp), không thêm dấu nhân trước sin, cos; chỉ số dưới `{_:..}`, mũ góc `{^:..}`, căn `{c:..}` đúng như PPT.
- Ví dụ, bài tập: đọc đủ đề → gợi ý → **dừng 2 giây** → lời giải. Không để lộ lời giải trước đó.
- Tên góc luôn có mũ trên đầu (Â, B̂; khung PPT viết `{^:A}`).
- Nhạc nền nhẹ tự tổng hợp: `"nhac": true` trong `github/bai.json`.
- Bài dài hơn 10 phút (khoảng 9000 ký tự lời đọc) thì đề nghị chia hai video.

## Làm video từ PPTX
- Khung dùng chung: `bai_hoc/khung_ppt.py`. Bảng tra: `.claude/skills/video-toan-co-giong/references/khung_ppt.md` (đọc bảng này, không đọc mã). Mẫu bài mới nhất: `bai_hoc/gtg.py`.
- Bài có miền nghiệm, đồ thị đường thẳng: xem hàm `mp()` trong `bai_hoc/bpt_hai_an.py`. Đổi PPTX sang PDF bằng `soffice` để xem hình slide.
- Chia một bài thành hai video: hai lớp cùng tệp, lớp sau đặt `trang_dau`; mỗi phần một mục trong `bai.json`.
- `scripts/trich_pptx.py` trích chữ gọn; `scripts/xem_thu.py` dựng thử bằng giọng câm và báo tràn chữ.
- Lệnh cụ thể nằm trong skill.

## Đã xong
- Video đạo hàm (không lời, ngắn, dài), giới hạn lớp 11 (người dùng khen), góc giữa AB và CD (60°).
- **Câu 3 đề HK1 Toán 10** (`cau3_hk1`): đã gửi Telegram. Đáp số S nhỏ nhất ≈ 47,2 nghìn m² (M4 cách D 14 m). Cách hiểu đề: bốn cột thẳng hàng, cách đều. Người dùng chưa phản hồi, có thể còn chữ đè hoặc lệch giọng.
- **Toán 10, Bài 1: Mệnh đề** (bản theo PPT 21 slide, 720p, giọng nam): người dùng nhận xét "tạm thời ổn". Làm trước khi có quy ước dừng 2 giây và nhạc nền.
- **Toán 10, Bài 2: Tập hợp** (`tap_hop`, giọng nam, có nhạc nền): video đã gửi Telegram, mã đã gộp vào `main`.
- **Câu 20, hợp lực ba lực** (`cau20`, đáp số 124 N, giọng nam, có nhạc nền): đã gửi Telegram ngày 26/12 (run 51943073430). Người dùng chưa phản hồi. Mã đã gộp vào `main`.
- **Toán 10, Bài 3: Bất phương trình bậc nhất hai ẩn** (`bpt_p1`, `bpt_p2`, cùng tệp `bpt_hai_an.py`, giọng nam, có nhạc nền): đã gửi Telegram ngày 26/12, chưa có phản hồi. Mã đã gộp vào `main`. Có hàm `mp()` vẽ miền nghiệm trên mặt phẳng toạ độ; chia nhiều video dùng `trang_dau`.
- **Toán 10, Bài 5: Giá trị lượng giác 0°–180°** (`gtlg_p1`, `gtlg_p2`, tệp `gtlg.py`, giọng nam, có nhạc nền và âm thanh hiệu ứng): đã gửi Telegram ngày 26/12 (bản sửa tiếng: run 51975265818, 51975268253), mã đã gộp vào `main`, chưa có phản hồi. Slide 7 gốc ghi sai 20°13′7″, video sửa thành 6″.
- **Toán 10, Bài 6: Hệ thức lượng trong tam giác** (`htl_p1`, `htl_p2`, tệp `htl.py`, giọng nam, có nhạc nền và âm thanh hiệu ứng): đã gửi Telegram ngày 28/12 (run 52290499698, 52290503108, mỗi run 14–16 phút), chưa có phản hồi. Video phần 1 đã gửi bị xén chữ đỉnh A, B ở hình Luyện tập 1 và 2 (trang 5, 8); đã sửa hình. Ngày 29/12 sửa công thức đúng như PPT và dựng lại cả hai; bản đang dùng tiêu đề "bản chỉ số" (run 52473344438, 52472587292). Mã đã gộp vào `main`. Chi tiết: `Bàn giao b6 - Hệ thức lượng.md`.
- **Toán 10, Bài 7: Giải tam giác và ứng dụng thực tế** (`gtg_p1`, `gtg_p2`, tệp `gtg.py`, giọng nam, có nhạc nền và âm thanh hiệu ứng): đã gửi Telegram ngày 28/12 (run 52297421437, 52297424743), chưa có phản hồi. Đề bài 3.10, 3.11 viết theo trí nhớ SGK, cần người dùng đối chiếu. Mã đã gộp vào `main`. Chi tiết: `Bàn giao b7 - Giải tam giác và ứng dụng thực tế.md`.
- **Toán 10, Bài 8: Các khái niệm mở đầu về vectơ** (`vecto_p1`, `vecto_p2`, tệp `vecto.py`, giọng nam, có nhạc nền và âm thanh hiệu ứng): đã gửi Telegram ngày 28/12 (run 52301152897, 52301156639), chưa có phản hồi. Khung có thêm kí hiệu vectơ `⟨AB⟩`. Mã đã gộp vào `main`. Chi tiết: `Bàn giao b8 - Các khái niệm mở đầu về vectơ.md`.
- **Toán 10, Bài 9: Tổng và hiệu của hai vectơ** (`tong_hieu_p1`, `tong_hieu_p2`): đã gửi Telegram ngày 28/12, chưa có phản hồi. Chi tiết: `Bàn giao b9 - Tổng và hiệu của hai vectơ.md`.
- **Toán 10, Bài 11: Tích vô hướng của hai vectơ** (`tich_vo_huong_p1`, `tich_vo_huong_p2`): đã gửi Telegram ngày 29/12, chưa có phản hồi, đã gộp vào `main`. Chi tiết: `BAN GIAO B11 - Tích vô hướng của hai vectơ.md`.
- **Toán 10, Bài 10: Tích của một vectơ với một số** (`tich_vecto_p1`, `tich_vecto_p2`, tệp `tich_vecto.py`): đã gửi Telegram ngày 28/12 (run 52309029328, 52309032678), phần 1 có thể bị gửi trùng. Chi tiết: `Bàn giao b10 - Tích của một vectơ với một số.md`.
- **Toán 10, Bài 14: Các số đặc trưng đo xu thế trung tâm** (`xu_the_p1`, `xu_the_p2`): đã gửi Telegram ngày 29/12, chờ người dùng xem, đã gộp vào `main`. Chi tiết: `BAN GIAO B14 - Các số đặc trưng đo xu thế trung tâm.md`.
- **Toán 10, Bài 13: Số gần đúng và sai số** (`sai_so_p1`, `sai_so_p2`): đã gửi Telegram ngày 29/12, chưa có phản hồi, đã gộp vào `main`. Chi tiết: `BAN GIAO B13 - Số gần đúng và sai số.md`.
- **Âm thanh chuyển cảnh, chuyển câu:** đặt `hieu_ung = True` trong lớp bài (`am_hieu_ung.py`, tự tổng hợp).
- **Toán 10, Bài 4: Hệ bất phương trình bậc nhất hai ẩn** (`he_bpt_p1`, `he_bpt_p2`, chung `he_bpt.py`, giọng nam, có nhạc nền): đã gửi Telegram ngày 26/12 (run 51954972285, 51954974306, mỗi run khoảng 17 phút). Chờ người dùng xem; mã đã gộp vào `main`. Dựng trước khi tắt bộ đệm Manim, nhưng nhật ký không có cảnh nào lấy từ đệm nên không bị mất giọng. Chia hai video thì đặt `bia`/`ket` = False ở lớp `BaiGiang`.
- `dau_vao/Sample.tex` (đề 22 câu): đã gửi vào bot, chạy khoảng 38 phút. Chưa có nhận xét; chưa rà toán trong đề.
- Mọi tệp bài học nằm trong `bai_hoc/`. Đường dẫn trong `bai.json` tính từ `bai_hoc/`.
- **Video tự động:** tải tệp vào `dau_vao/` trên `main` thì `video_tu_dong.yml` dựng và gửi Telegram, không tốn token. Cách viết: `dau_vao/HUONG_DAN.md`.
  - `.txt` (chữ, công thức), `.tex` (lời ở dòng `%doc:`), `.pdf` + `.txt` cùng tên, đề `ex_test`.
  - Mã: `github/video_tu_tep.py`, `canh_tu_dong.py`, `doc_tex.py`, `doc_pdf.py`, `doc_ex.py`, `doc_so.py` (đọc công thức thành lời).
  - Luồng này có nhạc nền và dừng 2 giây trước lời giải (đoạn mở đầu "Lời giải", "Đáp án", "Đáp số"; `ex_test` dừng sẵn). Chưa tự thêm gợi ý cách giải.

## Nhánh
- `main`: bản dùng cho phiên mới, đã có khung PPT và bài Tập hợp (commit `3dc4932`).
- `claude/gracious-archimedes-jjupd5`: **đừng xóa**. Chỉ nhánh này có `menh_de.py` bản 21 slide, lời đọc, ảnh và `ban_giao_lam_viec_PPTX.V01.md`. Bản Mệnh đề trên `main` là bản cũ. Người dùng đã chọn chưa gộp.

## Có thể làm thêm (người dùng chưa yêu cầu)
- Tách đề `ex_test` thành mỗi phần một video, dựng nhanh hơn.
- Sửa cách đọc công thức theo nhận xét (`doc_so.py`).

## Thêm bài mới vào workflow
1. Thêm mục vào `github/bai.json`: `tep`, `canh`, `latex`, `loi`, `giong` (tên thư mục), `tin`.
2. Thêm tên bài vào `inputs.video.options` trong `.github/workflows/dung_video.yml`.
3. Thư mục giọng phải có sẵn trong kho (bài dùng giọng AI: đặt một tệp ghi chú vào đó).
4. Bài không có `toan_bo.mp3` thì không chọn `co_san`.

## Chạy workflow từ phiên Claude
Bài mới đi trên nhánh riêng `video-<tên>`. Lệnh sau đã chạy được (phiên 23/12):

```bash
gh workflow run dung_video.yml --ref main -R khanhnguyennhatrang-prog/tao-video-toan-ngang -f video=cau3_hk1 -f giong=ai_nam -f chat_luong=720p -f tieu_de="..."
```

REST cũng dùng được. `ref` có thể là nhánh riêng, không cần gộp trước:

```bash
gh api -X POST repos/khanhnguyennhatrang-prog/tao-video-toan-ngang/actions/workflows/dung_video.yml/dispatches -f ref=main -f 'inputs[video]=goc' -f 'inputs[giong]=ai_nu'
```

```bash
gh api 'repos/khanhnguyennhatrang-prog/tao-video-toan-ngang/actions/runs?per_page=1' --jq '.workflow_runs[0]|{id,status,conclusion}'
```

## Cài đặt tại chỗ
- Thử `video_tu_tep.py` không có mạng TTS: tạo `edge_tts.py` giả (lớp `Communicate` ghi mp3 câm bằng ffmpeg) rồi đặt vào `PYTHONPATH`. Cài thêm `texlive-lang-other texlive-xetex texlive-pictures poppler-utils`.
- Cài apt: `ffmpeg pkg-config libpango1.0-dev libcairo2-dev python3-dev fonts-dejavu` và các gói LaTeX trong skill.
- Cài Manim trong venv (cài thẳng bằng pip bị lỗi khi build `srt`):

```bash
python3 -m venv /tmp/venv && /tmp/venv/bin/pip install -q -U pip setuptools wheel && /tmp/venv/bin/pip install -q manim==0.22.1
```

- Bài không theo PPT: xem thử bằng giọng câm (`01.wav`, `02.wav`... và `moc.json` dạng `[{"dai": giây, "cau": [0]}]`), dựng `-ql`.
- Dùng `Text` đã bọc `_khong_ngat`; không dùng `MarkupText` (tự xuống dòng làm chữ đè).

## Trên GitHub
- Phiên Claude không tải được Artifacts (máy chủ blob bị chặn), nên kiểm tra hình bằng `xem_thu.py` trước khi chạy workflow.
- **Lỗi mất giọng (đã sửa 26/12):** bộ đệm Manim làm rớt âm thanh. Đã tắt bộ đệm. Video dựng trước đó (Tập hợp, Bài 3, câu 20...) có thể cũng bị, dựng lại là hết.
- Bài 3 (26/12): hai lượt chạy song song, mỗi lượt khoảng 15–20 phút, không lỗi.
- Tạo giọng AI hay lỗi rồi tự thử lại: bài Tập hợp (64 đoạn) mất 37 phút, cả lần chạy khoảng 53 phút.
- Bot Telegram gửi tối đa 50 MB (Premium không nâng được). Video trên 40 MB được nén.
- Chỉ bước gửi Telegram lỗi thì chạy lại với `gui_lai` = số run cũ, không dựng lại. Video trong Artifacts giữ 14 ngày.
- Giọng AI được lưu trong cache của Actions theo từng đoạn.
- **Chưa chạy thật:** lưu giọng và nén ở mức 40 MB. Bài kế tiếp là lần thử đầu. Giọng bài Tập hợp chưa được lưu.

## Tiết kiệm token
- Mỗi video một phiên mới. Đề dạng chữ đỡ tốn hơn ảnh; bài giảng thì gửi PPTX.
- Bài theo PPT: chỉ đọc bảng tra khung; cắt hình bằng `cat_hinh.py`; xem thử đến khi hết `TRÀN` và `SAI THỨ TỰ`.
- Bài khác: chỉ đọc `goc.py` hoặc `gioi_han.py` làm mẫu. Không đọc các script, chỉ chạy.
- Ghi nhật ký cài đặt ra tệp, chỉ xem phần cuối. Báo lỗi hình bằng số slide.
- Commit và đẩy trước khi kết thúc lượt.

## Việc đang chờ
- Bài 14: chờ người dùng xem hai video.
- Bài 13: chờ người dùng xem hai video.
- Bài 12: chờ người dùng xem hai video; không dựng lại (bảng canh giữa áp dụng từ bài sau) (chi tiết ở `BAN GIAO B12 - Vectơ trong mặt phẳng tọa độ.md`).
- Bài 10, Bài 9: chờ người dùng xem các video.
- Bài 8: chờ người dùng xem hai video.
- Bài 7: chờ người dùng xem hai video và đối chiếu đề 3.10, 3.11 với SGK.
- Bài 6: chờ người dùng xem hai video.
- Bài 3: chờ người dùng xem hai video.
- Người dùng xem lại câu 3 HK1 nếu cần; sửa chữ đè, tràn mép khi họ báo.
- Chưa rõ người dùng thấy âm lượng nhạc nền của bài Tập hợp thế nào.

## Lưu ý
- Giọng nghỉ giữa đoạn và giữa câu gần bằng nhau thì dùng `cat_giong.py --bien`.
- `thu_am` (tin nhắn thoại gửi bot) chưa thử bằng giọng thật. `ai_nam` đã chạy thành công với bài `cau3_hk1`.
- Tiêu đề video đặt qua `tieu_de`. Nếu để trống, video lấy tên bài.
- Claude không nghe được âm thanh.
- File mp4 không lưu trong kho.
- Kho `thay-nguyen-news-bot` chỉ để tham khảo cách gửi Telegram, không sửa.
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".

## Lưu ý repo này
- Chỉ có video ngang. Tùy chọn `huong` đã bỏ.
- Chưa chép file mẫu `dau_vao/*.txt`, `*.tex`, `*.pdf`: đẩy các file này lên `main` sẽ chạy `video_tu_dong.yml` và gửi Telegram ngay.

## Luồng quay slide (không dùng Manim) — bàn giao phiên 26/12

**Đã có trên `main`:**
- Skill `.claude/skills/tao-video-tu-html/`: PPTX hoặc HTML bấm từng ý thành MP4 ngang, có lời đọc và tiếng động. PPTX dùng `scripts/pptx_video.py`.
- Workflow `video_slide.yml`: tải `TEN.pptx` + `TEN.md` vào `dau_vao_slide/` thì dựng bằng giọng edge-tts và gửi Telegram. Thiếu `.md` thì gửi bản lời mẫu. Cách viết: `dau_vao_slide/HUONG_DAN.txt`.
- Dừng 2 giây trước lời giải: tự nhận ý mở đầu bằng Lời giải/Giải/Trả lời/Đáp án/✓, chỗ khác ghi `[dừng]`.
- Luồng slide chưa có nhạc nền.

**Bài 5 quay slide (run 51984273508, 115 đoạn): người dùng nhận xét "rất tệ".** Chưa rõ tệ ở giọng, hình hay khớp lời: hỏi trước khi làm lại.
- Lỗi đã biết: trang 7 ghi 20°13′7″, đúng là 6″. Lời đọc đoạn `07_06` cũng đọc "bảy giây". Bản Manim đã sửa thành 6″, bản slide chưa sửa.
- Gửi Telegram mất kết nối 3 lần (mỗi lần khoảng 10 phút), cả lượt 58 phút; người dùng có thể nhận trùng video.

**Bài 1 quay slide:** dựng trong phiên bằng giọng nhân bản (Vbee), 151 đoạn, hơn 15 phút. Giọng nhân bản chỉ dùng khi người dùng cho phép, hỏi lại mỗi bài; không ghi mã giọng vào kho công khai.

**Người dùng chọn giữ kho công khai.** Cả `tao-video-toan-ngang` và `tao-video-toan-doc` đều công khai.

**Còn dở:**
- Xoá nhánh thử `claude/thu-luong-pptx` trên GitHub (phiên Claude không xoá được).
- Hai tệp `manim-toan-ngang.skill`, `manim-toan-doc.skill` đã gửi để người dùng tự lưu lên claude.ai, chưa rõ đã lưu chưa.
- Bản plugin `tao-video-tu-html` trên tài khoản chưa có tính năng dừng 2 giây.

**Bài 15 Các số đặc trưng đo độ phân tán** (29/12/2026): xem `BAN GIAO B15 - Các số đặc trưng đo độ phân tán.md`.


**Bài 16 Hàm số** (29/12/2026): xem `BAN GIAO B16 - Hàm số.md`.
**Phụ đề từng từ, thumbnail, intro/chuyển slide/outro** (29/12/2026): áp dụng cho bài mới, xem SKILL.md của `video-toan-co-giong`. Xem `BAN GIAO - Phụ đề, thumbnail, intro và outro.md`.

**Từ Bài 16:** không dùng ô phụ đề nữa; chữ trên slide chạy theo giọng đọc (`chu_chay = True`). Đã gộp vào `main`.

**Bài 17 Hàm số bậc hai** (30/12/2026): xem `BAN GIAO B17 - Hàm số bậc hai.md`.

**Bài 18 Dấu của tam thức bậc hai** (30/12/2026): xem `BAN GIAO B18 - Dấu của tam thức bậc hai.md`.

**Bài 19 Phương trình quy về phương trình bậc hai** (30/12/2026): xem `BAN GIAO B19 - Phương trình quy về phương trình bậc hai.md`.

**Bài 20 Phương trình đường thẳng** (30/12/2026): xem `BAN GIAO B20 - Phương trình đường thẳng.md`.

**Bài 21 Vị trí tương đối giữa hai đường thẳng** (30/12/2026): xem `BAN GIAO B21 - Vị trí tương đối giữa hai đường thẳng.md`.

**Bài 22 Đường tròn trong mặt phẳng toạ độ** (30/12/2026): xem `BAN GIAO B22 - Đường tròn trong mặt phẳng tọa độ.md`.

**Bài 23 Ba đường conic** (30/12/2026): xem `BAN GIAO B23 - Ba đường conic.md`.

**Bài 24 Quy tắc cộng và quy tắc nhân** (30/12/2026): xem `BAN GIAO B24 - Quy tắc cộng và quy tắc nhân.md`.
