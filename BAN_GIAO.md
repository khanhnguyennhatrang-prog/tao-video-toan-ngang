# Bàn giao (repo tao-video-toan-ngang) để làm tiếp ở cuộc trò chuyện mới

## Người dùng
- Trao đổi bằng tiếng Việt, câu ngắn, hay gửi ảnh màn hình khi cần hướng dẫn từng bước.
- Dạy toán lớp 11; bài gần nhất: góc giữa hai đường thẳng trong tứ diện.
- Giọng: tự tạo mp3, hoặc giọng AI. Bài góc dùng `ai_nu` (miễn phí). Từng từ chối để Claude gọi công cụ Vbee.
- Quan tâm tiết kiệm token.

## Quy trình
1. Người dùng gửi đề và lời giải. Kiểm tra lại toán.
2. Viết `loi_doc_<bai>.md`, gửi và chờ duyệt.
3. Người dùng chọn giọng: tự tạo, hoặc giọng AI.
4. Viết cảnh Manim, xem khung hình, thêm bài vào workflow, chạy workflow để gửi vào Telegram.
5. Gộp vào `main` khi người dùng đồng ý.

Chi tiết ở skill `.claude/skills/video-toan-co-giong/`. Những điều skill chưa ghi nằm dưới đây.

## Đã xong
- Video đạo hàm (không lời, ngắn, dài), giới hạn lớp 11 (người dùng khen), góc giữa AB và CD (60°).
- Mọi tệp bài học nằm trong `bai_hoc/`. Đường dẫn trong `bai.json` tính từ `bai_hoc/`.
- **Video tự động:** tải tệp vào `dau_vao/` trên `main` thì `video_tu_dong.yml` dựng và gửi Telegram, không tốn token. Cách viết: `dau_vao/HUONG_DAN.md`.
  - `.txt` (chữ, công thức), `.tex` (lời ở dòng `%doc:`), `.pdf` + `.txt` cùng tên, đề `ex_test`.
  - Mã: `github/video_tu_tep.py`, `canh_tu_dong.py`, `doc_tex.py`, `doc_pdf.py`, `doc_ex.py`, `doc_so.py` (đọc công thức thành lời).
- `dau_vao/Sample.tex` (đề 22 câu, góc và vuông góc): đã gửi vào bot, chạy khoảng 38 phút. Chưa có nhận xét; chưa rà toán trong đề.
- **Câu 3 đề HK1 Toán 10 (THPT A Trần Hưng Đạo, Ninh Bình), 23/12/2026:** nhánh `video-cau3-hk1` (chưa gộp vào `main`). Bài `cau3_hk1` trong `bai.json`, cảnh `bai_hoc/cau3_hk1.py`, lời đọc `bai_hoc/loi_doc_cau3_hk1_toan10.md`. Giọng `ai_nam`, tiêu đề "Đề học kỳ 1 Toán 10 năm 2026 - 2027 Trường THPT A Trần Hưng Đạo - Ninh Bình". Run 51329881253 thành công, đã gửi Telegram. Đáp số: S nhỏ nhất ≈ 47,2 nghìn m² (tại M4 cách D 14 m).
  - Run đầu 51318310781 bị hủy ở bước tạo giọng AI, chưa rõ nguyên nhân. Run lại thành công.
  - Người dùng chưa xem video; có thể còn lỗi chữ đè, lệch giọng. Chờ người dùng báo.
  - Cách hiểu đề: bốn cột nằm thẳng hàng, cách đều. M2 = (2·M1 + M4)/3.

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

## Xem thử tại chỗ
- Thử `video_tu_tep.py` không có mạng TTS: tạo `edge_tts.py` giả (lớp `Communicate` ghi mp3 câm bằng ffmpeg) rồi đặt vào `PYTHONPATH`. Cài thêm `texlive-lang-other texlive-xetex texlive-pictures poppler-utils`.
- Cài apt: `ffmpeg pkg-config libpango1.0-dev libcairo2-dev python3-dev fonts-dejavu` và các gói LaTeX trong skill.
- Cài Manim trong venv (cài thẳng bằng pip bị lỗi khi build `srt`):

```bash
python3 -m venv /tmp/venv && /tmp/venv/bin/pip install -q -U pip setuptools wheel && /tmp/venv/bin/pip install -q manim==0.22.1
```

- Dịch vụ edge-tts chỉ chạy trên GitHub. Xem thử tại chỗ bằng giọng câm: tạo `01.wav`, `02.wav`... và `moc.json` (dạng `[{"dai": giây, "cau": [0]}]`) trong một thư mục tạm, chép cảnh vào đó rồi dựng `-ql`.

## Tiết kiệm token
- Mỗi video một phiên mới (gửi tệp này cùng đề; đề dạng chữ đỡ tốn hơn ảnh).
- Chỉ đọc `goc.py` hoặc `gioi_han.py` làm mẫu. Không đọc các script, chỉ chạy.
- Ghi nhật ký cài đặt ra tệp, chỉ xem phần cuối; kiểm tra hình bằng `ghep_khung.py`.
- Commit và đẩy trước khi kết thúc lượt.

## Việc đang chờ người dùng quyết
- Cập nhật skill: cách cài bằng venv, script `xem_thu.py`, khóa `bai.json` và lệnh chạy workflow.
- Gộp nhánh `video-cau3-hk1` vào `main` khi người dùng đồng ý. Chưa đẩy bản bàn giao này lên GitHub: chờ người dùng đồng ý.
- Sửa lỗi chữ đè, tràn mép ở câu 3 nếu người dùng báo.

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
