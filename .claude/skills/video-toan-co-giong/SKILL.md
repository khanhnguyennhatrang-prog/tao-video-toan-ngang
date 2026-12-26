---
name: video-toan-co-giong
description: Làm video bài giảng toán tiếng Việt bằng Manim, có giọng đọc khớp từng đoạn. Dùng khi người dùng muốn video giải thích định nghĩa, công thức hay bài toán (đạo hàm, tích phân, giới hạn, hình học...), muốn ghép giọng đọc Vbee hoặc tự thu vào hoạt hình toán, hoặc muốn làm thêm một video theo kiểu bài đạo hàm, kể cả khi họ không nhắc tới Manim.
---

# Video toán có giọng đọc

Làm theo thứ tự. Lời đọc được chốt trước khi dựng hình, vì giọng đọc quyết định thời lượng, và sửa chữ sau khi tạo giọng làm người dùng tốn credit lần nữa.

## 1. Hỏi và viết lời đọc

Cần biết: chủ đề, lớp, độ dài. Chưa rõ lớp thì nêu giả định.

Viết `loi_doc_<chu_de>.md`:
- Chỉ có lời đọc, không tiêu đề, bảng hay ký hiệu, để chép thẳng vào Vbee.
- Số và công thức viết thành chữ ("sáu phẩy một", "h bình phương").
- Mỗi đoạn là một cảnh, các đoạn cách nhau một dòng trống.
- Khoảng 900 ký tự cho một phút giọng đọc.

Mạch bài: câu hỏi đời thường, ví dụ bằng số để người xem tự tính, định nghĩa, hình ảnh hình học, bài tập có đáp án, câu hỏi mở. Tự kiểm tra lại mọi phép tính.

Gửi file cho người dùng duyệt. Kiểm tra toán xong mới gửi, để chốt trong một lượt. Nhắc người dùng: gửi đề và lời giải dạng chữ thì đỡ tốn hơn ảnh chụp.

## Quy ước của người dùng (bắt buộc cho mọi video mới)

Áp dụng cho **tất cả ví dụ và bài tập**, theo đúng thứ tự:

1. Đọc đầy đủ đề bài, không tóm tắt. Đề hiện đủ trên màn hình.
2. Nêu gợi ý định hướng cách giải (chưa nói đáp án).
3. Dừng 2 giây.
4. Rồi mới đọc và hiện lời giải.

Cách làm: viết "đề + gợi ý" và "lời giải" thành hai đoạn lời đọc riêng; đoạn đầu dùng `self.doan(n, nghi=2)`. Không để lộ lời giải trên màn hình trước khi hết 2 giây.

Video có **nhạc nền nhẹ không vi phạm bản quyền**: thêm `"nhac": true` vào mục của bài trong `github/bai.json`; workflow trộn nhạc do `github/nhac_nen.py` tự tổng hợp. Dựng tại chỗ thì chạy `python github/nhac_nen.py video.mp4`.

## Người dùng gửi PPTX bài giảng (tương tự bài Mệnh đề)

PPTX cùng kiểu (slide bài giảng có thẻ màu, nhãn hoạt động, bảng, hình) thì **tự lấy mẫu dựng từ nhánh `claude/gracious-archimedes-jjupd5`**, không cần người dùng nhắc và không viết lại từ đầu. Bản `bai_hoc/menh_de.py` trên `main` là bản cũ, đừng dùng.

```bash
git fetch origin claude/gracious-archimedes-jjupd5
```

```bash
git show origin/claude/gracious-archimedes-jjupd5:bai_hoc/menh_de.py > bai_hoc/<bai_moi>.py
```

- Giữ các hàm dựng (`khoi`, `the`, `bang`, `anh`, `tieu_de`, lớp cảnh); thay các hàm slide, `THU_MUC`, tệp lời đọc.
- Mỗi phần tử gắn với một cụm từ trong lời đọc, đọc tới đâu hiện tới đó. `SLIDE=2,18` để dựng thử vài slide.
- Giữ hình của slide: ảnh lấy từ `ppt/media`, hình vẽ (tam giác, đường tròn, sơ đồ) thì vẽ lại.
- Mẫu đang để mỗi slide một đoạn lời. Với ví dụ, bài tập phải tách thêm đoạn để theo quy ước dừng 2 giây ở trên (sửa vòng lặp trong `construct`).
- Chữ dùng `Text` đã bọc `_khong_ngat`; không dùng `MarkupText` (tự xuống dòng làm chữ đè).
- Nếu nhánh đó không còn thì tìm `menh_de.py` trên `main` hoặc hỏi người dùng.

## 2. Giọng đọc

Người dùng tự tạo (Vbee hoặc thu âm) rồi gửi mp3. Dặn họ nghỉ khoảng 2 giây giữa các đoạn và dưới 1 giây giữa các câu, để khỏi phải dò mốc bằng tay. Không tự gọi công cụ tạo giọng tốn credit khi chưa được đồng ý.

## 3. Cắt giọng

```bash
python3 <thư mục skill>/scripts/cat_giong.py giong.mp3 loi_doc.md giong_doan
```

Script báo lỗi nếu số đoạn cắt được khác số đoạn trong lời đọc. Khi đó chỉnh `--nghi` (mặc định 0.8 giây) theo khoảng lặng thật, đừng đoán mốc. Nếu nghỉ giữa đoạn và giữa câu gần bằng nhau (hay gặp ở giọng nhân bản), đối chiếu số ký tự từng câu với các khoảng lặng rồi truyền `--bien giây1,giây2,...`.

## 4. Dựng hình

Khi cài hay dựng, ghi nhật ký ra tệp và chỉ xem phần cuối khi lỗi, để khỏi tốn token:

```bash
pip install -q manim > /tmp/cai.log 2>&1 || tail -20 /tmp/cai.log
```

```bash
manim -ql -v WARNING --progress_bar none canh_mau.py BaiGiang > /tmp/dung.log 2>&1 || tail -30 /tmp/dung.log
```

Chép `assets/canh_mau.py` cạnh thư mục giọng rồi viết mỗi đoạn thành một khối `with self.doan(n):`. `self.cau(k)` chờ tới câu thứ k (đếm từ 0). Sau câu hỏi cho người xem, để `nghi=4` đến `8`.

Cần Python, ffmpeg, `pip install manim`; trên Ubuntu thêm `libpango1.0-dev libcairo2-dev pkg-config python3-dev`. Công thức `MathTex` cần `texlive-latex-extra texlive-fonts-recommended texlive-science dvisvgm cm-super`. Chữ tiếng Việt dùng `Text` với font DejaVu Sans, không đưa vào `MathTex`.

```bash
manim -ql canh_mau.py BaiGiang   # bản nháp
manim -qm canh_mau.py BaiGiang   # 720p để giao
```

## 5. Kiểm tra trước khi giao

Ghép khung cuối mỗi đoạn vào một ảnh rồi xem ảnh đó, không mở từng khung 720p:

```bash
python3 <thư mục skill>/scripts/ghep_khung.py video.mp4 khung.json luoi.png
```

`canh_mau.py` tự ghi `khung.json` khi dựng. Cảnh viết theo mẫu cũ thì truyền mốc giây, ví dụ `8.5,20,31.2`. Không xóa hình bên trong khối `self.doan`, nếu không khung cuối sẽ trống.

Xem: chữ chồng nhau, tràn mép, sai dấu, sai số. Chỉ khi một ô khó đọc mới trích riêng khung đó ở cỡ lớn. Claude không nghe được âm thanh, nên nói rõ điều đó và nhờ người dùng xem một lượt.

## 6. Sau mỗi video

Luôn làm hai việc:
1. Gửi file lời đọc cho người dùng.
2. Hỏi họ muốn tự thu âm hay dùng giọng AI cho bản tiếp theo, rồi dựng video có tiếng theo lựa chọn đó. Giọng AI tốn credit (Vbee) thì nói rõ và chờ đồng ý.

Nếu kho có `.github/workflows/dung_video.yml`, người dùng tự làm được trên GitHub: chọn `giong` là `thu_am` (tin nhắn thoại gửi bot Telegram) hoặc `ai_nu`, `ai_nam` (edge-tts). Bài mới muốn dựng trên GitHub phải được thêm vào `github/bai.json` và vào `inputs.video.options` của workflow này, rồi chạy workflow để gửi vào Telegram.

## 7. Khi đăng

Gợi ý người dùng gắn nhãn giọng AI trên YouTube và Facebook, và kiểm tra gói giọng đọc có cho dùng thương mại không. Chính sách thay đổi, nên tra lại khi được hỏi.
