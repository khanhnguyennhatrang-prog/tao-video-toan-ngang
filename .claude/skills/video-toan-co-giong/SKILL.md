---
name: video-toan-co-giong
description: Làm video bài giảng toán tiếng Việt bằng Manim, có giọng đọc khớp từng đoạn. Dùng khi người dùng muốn video giải thích định nghĩa, công thức hay bài toán (đạo hàm, tích phân, giới hạn, hình học...), muốn ghép giọng đọc Vbee hoặc tự thu vào hoạt hình toán, hoặc muốn làm thêm một video theo kiểu bài đạo hàm, kể cả khi họ không nhắc tới Manim. Cũng dùng khi họ gửi PPTX và nói "làm video ngang", "giọng AI nam", "theo quy ước trong kho" (không dùng tao-video-tu-html).
---

# Video toán có giọng đọc

**Cần kho `tao-video-toan-ngang`**: khung slide (`bai_hoc/khung_ppt.py`), công cụ (`github/`) và workflow nằm trong kho.

**Một bài từ PPTX, trọn vòng** (người dùng gửi PPTX và nói "làm video ngang, giọng AI nam, theo quy ước trong kho"):
1. Lấy bản mới nhất (mục 0). 2. Trích chữ, xem ảnh slide, kiểm tra toán. 3. Viết lời đọc (công thức dạng
`[hiện|đọc]`), dựng thumbnail, gửi cả hai và **chờ duyệt**. 4. Cắt hình, viết cảnh, `xem_thu.py`, xem cả trạng thái đề.
5. `bai.json`: `"nhac": true, "phu_de": false, "clip": true` (lớp bài đặt `chu_chay = True`), phần 1 thêm `"thumb"`, thêm `"chuyen"` nếu muốn đoạn chuyển
sau một màn hình khó. 6. Chạy workflow, đặt lệnh chờ chạy nền. 7. Báo đẩy, bàn giao, **hỏi trước khi gộp vào `main`**.

Làm theo thứ tự. Lời đọc được chốt trước khi dựng hình, vì giọng đọc quyết định thời lượng, và sửa chữ sau khi tạo giọng làm người dùng tốn credit lần nữa.

## 0. Đầu phiên: lấy bản mới nhất

Nhiều phiên cùng sửa kho này. Trước khi đọc skill hay viết gì, chạy `git fetch origin && git merge --no-edit origin/main` trên nhánh đang làm, rồi **đọc lại skill này và `references/khung_ppt.md`** nếu chúng đổi (`git diff HEAD@{1} -- .claude`).

## 1. Hỏi và viết lời đọc

Cần biết: chủ đề, lớp, độ dài. Chưa rõ lớp thì nêu giả định.

Viết `loi_doc_<chu_de>.md`:
- Chỉ có lời đọc, không tiêu đề hay bảng. Công thức viết `[chữ hiện|chữ đọc]` (xem "Chữ trên slide chạy theo giọng đọc").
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

**Công thức trên màn hình viết như trong PPT:**
- Phân số viết tử trên, gạch ngang, mẫu dưới (`{f:tử|mẫu}`), kể cả ½. Chỉ gộp một dòng khi hết chỗ.
- **Tên góc luôn có mũ trên đầu** (Â, B̂, góc BAC đội mũ), người dùng yêu cầu: `{^:A} = 60°`, `sin {^:A}`,
  `{^:BAC}`; cảnh Manim thuần dùng `MathTex` với `\widehat{A}`. Áp dụng cho mọi chỗ chữ chỉ **góc** (đề, gợi ý,
  lời giải, trắc nghiệm, thẻ công thức), kể cả khi slide hoặc đề gõ thiếu mũ. Chữ chỉ đỉnh, điểm, cạnh thì không
  ("tam giác ABC", "tại A", "cạnh a"). Chữ góc tự vẽ trên hình cũng theo quy ước này. Lời đọc giữ "góc A".
- Dấu nhân: PPT viết liền thì viết liền (`2bc cos A`, `2R sin A`), không tự thêm `·` trước sin, cos.
- **PPT ghi sao ghi vậy:** chỉ số dưới `{_:IBC}` (S của tam giác IBC), mũ góc `{^:A}`, căn `{c:...}`. Không viết `S(IBC)`, `góc BMC`, `√(...)`.
- Tích vô hướng viết có cách hai bên (`⟨u⟩ · ⟨v⟩`); viết liền thì hai mũi tên gần như dính thành một.
- Trước khi viết cảnh, đọc công thức gốc trong PPTX (`m:f`, `m:sSub`, `m:acc`, `m:rad`); bản chữ của `trich_pptx.py` làm mất các ký hiệu này.

Video có **nhạc nền nhẹ không vi phạm bản quyền**: thêm `"nhac": true` vào mục của bài trong `github/bai.json`; workflow trộn nhạc do `github/nhac_nen.py` tự tổng hợp. Dựng tại chỗ thì chạy `python github/nhac_nen.py video.mp4`.

## Chữ trên slide chạy theo giọng đọc (người dùng duyệt 29/12/2026, áp dụng cho mọi bài mới, không hỏi lại)

**Không tạo ô phụ đề riêng.** Chữ có sẵn trên slide hiện từng từ theo giọng đọc và tô vàng từ đang đọc: lớp bài đặt
`chu_chay = True` (`bai_hoc/chu_chay.py`), mục trong `bai.json` để `"phu_de": false`. Tiêu đề, chân trang, bảng và hình
hiện nguyên khối. Lời đọc càng sát chữ trên slide thì tô sáng càng khớp. Mốc từng từ do edge-tts trả về
(`tao_giong_ai.py`); giọng thu âm hay Vbee không có mốc thì ước theo số ký tự, phải báo người dùng.
- Trong lời đọc, **mọi công thức, kí hiệu** viết `[chữ hiện|chữ đọc]`, ví dụ `[s²|s bình phương]`,
  `[Q₃ − Q₁|Q ba trừ Q một]`, viết bằng kí tự Unicode (`ΔQ`, `x̄`, `√`, `₁`, `²`), không dùng cú pháp `{f:..}`.
  Giọng đọc "chữ đọc", "chữ hiện" dùng để khớp với chữ trên slide. Cụm trong `the(...)` vẫn viết theo chữ đọc.
  Số thường cũng nên viết `[9,2|chín phẩy hai]`. Không lồng ngoặc, không xuống dòng trong cụm; ngoặc vuông trong
  chữ hiện viết `［ ］`. Dấu `|` (giá trị tuyệt đối) trong chữ hiện làm hỏng cả cụm: viết `∣` (U+2223), và dùng
  đúng kí tự đó trong `{f:tử|mẫu}` của cảnh.
- Cách đọc kí hiệu đã dùng (giữ thống nhất): x "ích", c "xê", b "bê", R "rờ", Δ "đen ta", π "pi".
- Vì vậy lời đọc bài mới không còn "chép thẳng vào Vbee" được. Người dùng cần giọng Vbee thì đưa bản chỉ còn chữ đọc.
- Thử trong phiên bằng giọng câm: `moc.json` thêm `"tu": [[giây đầu, giây cuối, chữ hiện], ...]` theo `moc_tu.tach`.
- Thử `tao_giong_ai.py` ngay trong phiên: mạng phải cho `speech.platform.bing.com` (môi trường `tao-video-toan-ngang`),
  và phải cho edge-tts tin chứng chỉ của proxy (gán `edge_tts.communicate._SSL_CTX` bằng
  `ssl.create_default_context(cafile="/root/.ccr/ca-bundle.crt")`). Qua proxy hay lỗi và thử lại nên chậm; trên
  GitHub Actions không cần gì thêm.

Thumbnail làm trước khi cài manim: phải cài đủ font trước (`apt-get update && apt-get install -y fonts-open-sans fonts-dejavu fonts-liberation fonts-crosextra-caladea`),
nếu không script báo `cannot open resource` (chỉ cài Open Sans thì chưa đủ).

**Thumbnail** (`github/thumbnail.py`, PNG 1280×720, theo mẫu "Toán Thầy Nguyên" người dùng chọn ngày 29/12/2026, đừng
đổi bố cục): mỗi bài một tấm, bài hai video dùng chung, **không ghi số phần**.
`--chuong "CHƯƠNG V • BÀI 15" --ten "DÒNG 1|DÒNG 2" --hinh <hình minh hoạ của bài> --ra bai_hoc/thumbnail/<bai>.png`
(`--lop` khi khác Toán 10). Tên bài tối đa 2 dòng. Hình minh hoạ lấy hình bìa đã cắt, không lấy hình có đáp án.
Xem lại ảnh, gửi người dùng cùng lời đọc, và thêm `"thumb": "thumbnail/<bai>.png"` vào mục phần 1 trong `bai.json`
để workflow gửi Telegram.

## Intro, chuyển slide, outro (người dùng yêu cầu, áp dụng cho mọi video mới)

Đoạn phim ở `github/clip/` (`intro`, `chuyen`, `outro`); workflow ghép bằng `github/ghep_clip.py` khi mục trong `bai.json`
có `"clip": true`. **Mỗi video chỉ một đoạn chuyển**, đặt giữa video (mặc định) hoặc ngay sau khi giải xong một màn hình
khó: thêm `"chuyen": <số màn hình>` (đếm như `xem_thu.py`). Nhạc nền không đè lên ba đoạn phim.

## Font và canh chữ (video theo PPT; người dùng đã duyệt ngày 29/12/2026, không hỏi lại)

| Chỗ | PowerPoint | Trong video (miễn phí) |
|---|---|---|
| Tiêu đề chính, mỗi slide một cái ("Bài tập 4.11 và 4.12", "Sơ đồ tổng kết bài học") | Segoe UI | Open Sans đậm |
| Mọi chữ còn lại | Arial | Liberation Sans (cùng bề rộng Arial) |
| Công thức, biến số, tên điểm | Cambria Math | Caladea (cùng bề rộng Cambria), biến và tên điểm in nghiêng |

- Chữ trong thẻ canh **sát dưới nhãn thẻ**, không canh giữa theo chiều dọc.
- Nội dung **trong bảng canh giữa ô**, cả ngang lẫn dọc, kể cả dòng tiêu đề (người dùng yêu cầu 29/12/2026). `bang`, `bang_giai` trong `khung_ppt.py` đã làm sẵn; bảng tự vẽ cũng canh giữa.
- `khung_ppt.py` đã làm sẵn cả ba: cứ viết chữ thường, khung tự nhận ra công thức. Sau khi dựng thử, nhìn xem có chữ thường bị in nghiêng (hoặc biến bị bỏ sót) thì sửa `khoang_nghieng`.
- Máy dựng cần `fonts-liberation fonts-crosextra-caladea fonts-open-sans` (workflow `dung_video.yml` đã cài). Thiếu font thì Pango lặng lẽ thay font khác.
- Không chép Segoe UI, Cambria Math vào kho (có bản quyền). Selawik thiếu dấu tiếng Việt, không dùng.
- Bài cũ (đến Bài 10) làm bằng DejaVu Sans; dựng lại bài cũ thì soát lại mọi slide vì chữ xuống dòng khác.

## Người dùng gửi PPTX bài giảng (slide có thẻ màu, nhãn hoạt động, bảng, hình)

Dùng khung có sẵn, không viết lại. Đọc `references/khung_ppt.md` thay cho mã khung và bài mẫu.

1. Trích chữ (đừng tự in hết shape, tốn token). Cần xem hình slide thì đổi sang PDF rồi ghép ảnh nhỏ:

```bash
python3 <thư mục skill>/scripts/trich_pptx.py bai.pptx <thư mục tạm>/anh
```

2. Viết `bai_hoc/loi_doc_<bai>.md`, gửi và **chờ người dùng duyệt** (không bỏ bước này, kể cả khi giọng miễn phí). Bài dài hơn 10 phút (khoảng 9000 ký tự) thì đề nghị chia hai video. Với ví dụ, bài tập: "đề + gợi ý" và "lời giải" là hai đoạn; đoạn giải mở đầu bằng "Lời giải", "Đáp án" hoặc "Đáp số" để khung tự dừng 2 giây.
   Slide thiếu đề bài (chỉ có lời giải): viết đề theo SGK để đọc và hiện đủ, và **nói rõ cho người dùng đối chiếu**.
   Những điều rút ra từ các bài đã làm:
   - Slide không có gợi ý thì tự viết (không lộ đáp án), và nói rõ cho người dùng.
   - Slide ghi "Trả lời" hoặc "Giải" thì lời đọc vẫn mở đầu "Lời giải" hoặc "Đáp án", nếu không sẽ không dừng 2 giây.
   - Hình, bảng trên slide có sẵn đáp án (vận tốc đã tính, ô Đ/S): chỉ cho hiện ở đoạn giải (`bang_giai`, `hinh_o` đoạn giải).
   - Vectơ viết `⟨AB⟩`, `⟨v_a⟩`; không chép kí hiệu từ `trich_pptx.py` (mất mũi tên), đối chiếu ảnh slide. Lời đọc viết "vectơ A B".
   - Hình slide có chữ hiện lỗi kiểu "v_a" thì vẽ đè nhãn bằng PIL lên ảnh đã cắt.
   - Một trang có ba bài tập trở lên, hoặc thẻ phải thu chữ dưới cỡ 18: tách hai màn hình cùng số trang (đề ở lại cùng lời giải).
   - Hệ phương trình viết có ngoặc nhọn hai dòng `{h:x = 5|y = 0}`, không viết liền bằng dấu chấm phẩy.
   - Hình vẽ bằng shape trong PPTX có đáp án: xoá nét và nhãn đó khỏi bản sao PPTX rồi chạy lại `cat_hinh.py` để ra bản `_de` (cách này sạch hơn tô trắng bằng PIL).
   - Hình vẽ sẵn mũi tên tổng, hiệu hay điểm cần tìm cũng là đáp án: chỉ hiện ở đoạn giải.
   - Hình đã vẽ sẵn điểm cần tìm (M, I, K, E, F), trụ đỡ, đường dựng phụ: làm thêm bản `h<slide>_de.png` bằng PIL (tô trắng phần thừa, hoặc vẽ lại đoạn thẳng, tam giác), hiện ở đoạn đề, rồi vẽ đè bản đầy đủ ở đoạn giải. Mở ảnh cắt ở cỡ gốc để lấy toạ độ, đừng ước lượng từ ảnh ghép.
   - Ô "Gợi ý" trên slide mà thực ra là câu trả lời: tự viết gợi ý khác ở đoạn đề, nội dung ô đó chỉ hiện ở đoạn giải (đổi nhãn "Trả lời"), và nói rõ cho người dùng.
   - Số đúng, sai số (PPT dùng `m:bar`, bản chữ làm mất gạch): viết `{~:a}`, đọc "a ngang"; Δₐ đọc "đen ta a", δₐ đọc "đen ta nhỏ a". Căn bậc ba `{k:7}`. LibreOffice mất chỉ số 3 của căn bậc ba: xem XML.
   - Thẻ thấp (khoảng 100 pt) không chứa nổi phân số hai tầng: tách thành màn hình thứ hai cùng số trang (mẫu `s8b` trong `sai_so.py`).
   - Số hàng nghìn ("3 574 625") đổi dấu cách thành dấu cách không ngắt (mẫu `muc()` trong `sai_so.py`).
   - LibreOffice có thể làm mất chữ vectơ (u, v, F) khi đổi sang PDF: lấy chữ theo `trich_pptx.py`, không theo ảnh.
   - Slide chỉ có lời giải nhưng trang chật: để đề và lời giải cùng chỗ, thẻ giải ở đoạn sau vẽ đè lên thẻ đề (mẫu `s12` trong `tong_hieu.py`).
   - Số có dấu cách ("22 148 N") có thể bị ngắt đôi ở cuối dòng: tách câu thành hai dòng trong thẻ.
   - Slide hoạt động thiếu câu hỏi (chỉ có đáp án a, b) hoặc "Vận dụng" không có đề: viết đề, hiện thành thẻ đề trên màn hình, và nói rõ cho người dùng.
   - Hàng "Cộng dồn", cột "đã sắp xếp" trong bảng cũng là lời giải: hiện ở đoạn giải (`bang_giai` với `so_cot_de=0` nếu cột đầu là đáp án).
   - Công thức hay nhận xét trên slide chưa đúng về toán: giữ theo slide, nói rõ cho người dùng khi gửi lời đọc.
   - Hình cắt từ ảnh SGK có thể dính mẩu tiêu đề bên cạnh (tô trắng); hình có nhiều khoảng trắng giữa hình và chú thích thì dồn lại bằng PIL. Sửa tay xong đừng chạy lại `cat_hinh.py` đè lên (cắt lại thì xuất ra thư mục tạm).
   - Chữ chạy theo giọng nằm ở lớp trên cùng: **không che được thẻ chữ bằng hình hay nền vẽ đè**. Đề và lời giải cần chung một chỗ thì tách hai màn hình cùng số trang (Bài 17: `s14a`, `s14b` trong `bac_hai.py`).
   - Trang gộp ví dụ và luyện tập (mỗi bên đã có sẵn lời giải): tách mỗi bài một màn hình, thẻ đề rộng ở trên, thẻ lời giải ở dưới (hàm `bai()` trong `bai_hoc/quy_ve.py`).
   - Đáp án là tập một phần tử, lời đọc viết "tập nghiệm chỉ gồm số hai", không viết "gồm hai" (nghe thành hai nghiệm).
   - Nhãn hình thò ra ngoài ô "Khung hình" (tên đỉnh lục giác ở Bài 23) bị xén, mà viền khung còn cắt ngang chữ: trên bản sao PPTX
     bỏ nét và nền của ô đó (`shape.line.fill.background()`, `shape.fill.background()`), đổi sang PDF, `pdftoppm -r 300` rồi cắt rộng hơn bằng PIL.
   - Đếm ký tự đọc: bỏ phần "hiện" bằng regex `\[[^\[\]|]*\|([^\[\]|]*)\]` → `\1`; `moc_tu` nằm ở `github/` (cần `PYTHONPATH=github`).
   - Bài có khoảng 20 ví dụ, bài tập (Bài 20): tổng 15 000 ký tự đọc, chia phần 1 lý thuyết kèm ví dụ (8 900), phần 2 vận dụng và
     bài tập (6 400). Đếm ký tự bằng `moc_tu.tach` trước khi gửi duyệt rồi mới chốt chỗ chia, đừng chia theo cảm tính.
   - `bang_giai` hiện đáp án theo từng hàng. Lời đọc đi theo cột (hết `a > 0` rồi tới `a < 0`) thì tự dựng bằng `bang` và cho hiện từng ô (mẫu `s12` trong `bac_hai.py`).
3. Cắt hình bằng `scripts/cat_hinh.py`, rồi viết `bai_hoc/<bai>.py` theo `references/khung_ppt.md`, ưu tiên khối ghép sẵn (`trang_bia`, `de_giai`, `buoc`, `trac_nghiem`, `trang_ket`).
   Ảnh cắt xong phải ghép lại xem: khung hình sát chữ làm xén tên đỉnh (cắt lại rộng hơn bằng PIL); nhãn chỉ số dưới hiện thành "v_r" thì vẽ đè.
4. Khung slide khác (màu, chân trang, vị trí tiêu đề) thì sửa trong `khung_ppt.py`.
5. Xem thử (trong `bai_hoc`, bằng Python có manim), rồi mở các ảnh `luoi*.png`; sửa xong chỉ dựng lại slide đó (số là thứ tự màn hình, lệch số trang nếu có trang tách đôi; `chuyen` trong `bai.json` cũng đếm theo số này):

Trước khi dựng thử, kiểm mọi mốc chữ một lượt (`xem_thu.py` dừng ở cụm thiếu đầu tiên; chạy trong `bai_hoc`):
`python <thư mục skill>/scripts/kiem_cum.py <bai> <Lop1> <Lop2>`. Hay sai ở chỗ cụm lấy theo chữ trên slide
("thuộc (C)") mà lời đọc viết khác ("thuộc C").

```bash
python <thư mục skill>/scripts/xem_thu.py <bai>.py <Lop> loi_doc_<bai>.md giong_<bai> <thư mục tạm>/thu 14,17
```

   `xem_thu.py` chỉ chụp trạng thái cuối mỗi màn hình. Màn hình có thẻ hay hình vẽ đè thì xem riêng trạng thái đề, gộp mọi màn hình như vậy vào một lớp tạm rồi xoá tệp tạm (đừng tự tạo thư mục giọng tạm, `xem_thu.py` tự tạo):

```python
from <bai> import *
def loc(f, d):  # chỉ giữ đoạn d
    return lambda: [(0, c, m) for k, c, m in f() if k == d]
class De(BaiGiang):
    slide, so_doan = [loc(s2, 0), loc(s3, 0)], [1, 1]
    loi_doc, giong = "_de.md", "_de_giong"   # _de.md: đúng các đoạn đề đó
    bia, ket, trang_dau = False, False, 2
```

6. Thêm bài vào `github/bai.json` (`"nhac": true`, `"phu_de": false`, `"clip": true`, phần 1 thêm `"thumb"`), `options` của `dung_video.yml`, tạo thư mục giọng có tệp ghi chú.
   `bai.json` mỗi bài một dòng: chèn thêm dòng bằng chữ, đừng `json.load` rồi `json.dump` cả tệp (đổi định dạng hàng trăm dòng).

Workflow lưu giọng AI theo từng đoạn (chạy lại chỉ tạo đoạn bị sửa), nén video xuống dưới 40 MB. Chỉ bước gửi Telegram lỗi thì chạy lại với `gui_lai` = số run cũ, không dựng lại.

## 2. Giọng đọc

Người dùng tự tạo (Vbee hoặc thu âm) rồi gửi mp3. Dặn họ nghỉ khoảng 2 giây giữa các đoạn và dưới 1 giây giữa các câu, để khỏi phải dò mốc bằng tay. Không tự gọi công cụ tạo giọng tốn credit khi chưa được đồng ý.

## 3. Cắt giọng

```bash
python3 <thư mục skill>/scripts/cat_giong.py giong.mp3 loi_doc.md giong_doan
```

Script báo lỗi nếu số đoạn cắt được khác số đoạn trong lời đọc. Khi đó chỉnh `--nghi` (mặc định 0.8 giây) theo khoảng lặng thật, đừng đoán mốc. Nếu nghỉ giữa đoạn và giữa câu gần bằng nhau (hay gặp ở giọng nhân bản), đối chiếu số ký tự từng câu với các khoảng lặng rồi truyền `--bien giây1,giây2,...`.

## 4. Dựng hình

Khi cài hay dựng, ghi nhật ký ra tệp và chỉ xem phần cuối khi lỗi, để khỏi tốn token:

Phiên Claude trên web (Ubuntu) chưa có manim; `pip install` thẳng bị lỗi, phải cài gói hệ thống trước rồi dùng venv:

```bash
(apt-get update -qq && apt-get install -y -qq ffmpeg pkg-config libpango1.0-dev libcairo2-dev python3-dev fonts-dejavu fonts-liberation fonts-crosextra-caladea fonts-open-sans && python3 -m venv /tmp/venv && /tmp/venv/bin/pip install -q -U pip setuptools wheel && /tmp/venv/bin/pip install -q manim==0.22.1) > /tmp/cai.log 2>&1 || tail -20 /tmp/cai.log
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

Bài theo PPT: trước khi chạy workflow, đối chiếu từng công thức trên khung hình với slide gốc (phân số, chỉ số dưới, mũ góc, căn, dấu nhân). Người dùng muốn giống hệt; lỗi một loại thì rà hết loại đó ở cả hai phần, đừng chỉ sửa chỗ họ chỉ.

Thời gian chạy workflow: lần đầu khoảng 15 phút mỗi video (tạo giọng), dựng lại khi lời đọc không đổi khoảng 5 phút. Đặt `tieu_de` ghi rõ bản sửa để người dùng phân biệt trong Telegram.

Bài 17 (hai phần chạy song song, giọng tạo mới, mỗi phần khoảng 8 500 ký tự đọc) chỉ mất 11–13 phút: số trên là mức chậm. Bài 18 (hai phần song song, giọng mới, mỗi phần 7 000–8 300 ký tự đọc) mất 11 phút. Bài 19 (hai phần song song, giọng mới, 7 600 và 5 800 ký tự đọc) mất 9–10 phút: bài cỡ này báo người dùng 15 phút.
Bài 20 (hai phần song song, giọng mới, 8 900 và 6 400 ký tự đọc) mất 10–12 phút.
Bài 21 (hai phần song song, giọng mới, 8 100 và 9 700 ký tự đọc) mất 12–14 phút.
Bài 22 (hai phần song song, giọng mới, 6 500 và 8 300 ký tự đọc) mất khoảng 11 phút.
Bài 23 (hai phần song song, giọng mới, khoảng 10 000 ký tự đọc mỗi phần) mất 21–24 phút: cỡ này báo 25 phút.
Bài 24 (hai phần song song, giọng mới, 6 400 và 7 200 ký tự đọc) mất khoảng 16 phút.

Đã sửa ảnh, `khung_ppt.py` hay script cắt hình thì xem lại **mọi slide** dùng tới nó, cả hai phần, trước khi chạy workflow; chỉ xem vài slide từng làm lọt hình bị xén vào video đã gửi.

Chạy workflow từ phiên Claude (được cả trên nhánh chưa gộp); mỗi lần chạy gửi một video vào Telegram:

```bash
gh api -X POST repos/<chủ>/<kho>/actions/workflows/dung_video.yml/dispatches -f ref=<nhánh> -f 'inputs[video]=<bài>' -f 'inputs[giong]=ai_nam' -f 'inputs[chat_luong]=720p' -f 'inputs[tieu_de]=...'
```

Chờ workflow bằng một lệnh Bash chạy nền (lặp `gh api .../actions/runs/<id>` mỗi 60 giây tới khi `completed`),
không hỏi liên tục. Vừa bấm chạy thì **báo người dùng thời gian dự kiến**: video 11–13 phút, giọng tạo mới, mất khoảng 25 phút (đo ở Bài 12, hai phần chạy song song); dựng lại khi giọng đã lưu thì ngắn hơn; có thể thêm 10 phút mỗi lần bước gửi Telegram mất kết nối. Đang chờ mà người dùng hỏi thì xem `steps` trong `actions/runs/<id>/jobs` để nói đang ở bước nào. Mỗi video 7–10 phút dựng khoảng 10–15 phút; hai phần chạy song song được. Giọng mới cho lời đọc khoảng 10 000 ký tự mỗi phần thì
lâu hơn: Bài 14 mất 21 và 27 phút (bước tạo giọng chiếm phần lớn), nên báo 30 phút. Trong nhật ký, dòng `::error::Video hon 50 MB` là
chữ của script được in lại, không phải lỗi; xem `conclusion` và dòng `ls -l` của tệp mp4.

Phiên web có thể không tải được Artifacts (máy chủ `blob.core.windows.net` bị chặn): đừng thử vòng, soát bằng ảnh `xem_thu.py`, xem nhật ký job để biết đã gửi Telegram, và nói rõ chưa xem bản cuối. Nhật ký có "mat ket noi, thu lai" ở bước gửi thì báo người dùng có thể bị gửi trùng.

Nhiều phiên làm song song trên kho này: trước khi gộp vào `main` thì `git fetch`, trộn `main` vào nhánh. Nếu `khung_ppt.py` có thay đổi từ hai phía, dựng `xem_thu.py` mọi bài theo PPT ở cả `main` lẫn bản đã trộn rồi so ảnh; không đẩy đè.

## 6. Sau mỗi video

**Báo ngay bằng thông báo đẩy:** khi workflow xong hoặc lỗi, gọi `PushNotification` (tải bằng `ToolSearch`) rồi mới viết trong khung chat. Người dùng không theo dõi khung chat (Bài 14: trách vì không được báo).

**Video đã gửi:** người dùng góp ý trình bày thì sửa khung cho các video sau và **hỏi trước khi dựng lại** video cũ (Bài 12: không muốn dựng lại).

**Bàn giao:** ghi tệp `BAN GIAO B<số> - <tên bài>.md` ở gốc kho (ví dụ `BAN GIAO B11 - Tích vô hướng của hai vectơ.md`), thêm một dòng vào `BAN_GIAO.md`, rồi gửi tệp cho người dùng.

**Logo:** `bai_hoc/logo/logo_thay_khanh.png` là hình thầy đứng (cả người), người dùng muốn giữ hình này (29/12/2026). Đã làm sạch viền răng cưa và thêm viền trắng. Logo mờ là do hiển thị quá nhỏ và thu nhỏ lúc dựng: khung PPT đặt cao 80 px (tên bên trái), thu sẵn bằng `anh_logo()`. Đừng thu nhỏ lại.

Luôn gửi file lời đọc cho người dùng.

**Mô tả YouTube đi kèm mọi video** (người dùng yêu cầu 31/12/2026): mỗi video một tệp `bai_hoc/mo_ta/<video>.txt`,
khai `"mo_ta"` trong `bai.json`; workflow gửi Telegram cùng video. Gửi người dùng duyệt cùng lời đọc.
Theo mẫu đã duyệt `mo_ta/dem_p1.txt`, `dem_p2.txt`:
- Văn bản thuần, không Markdown, không LaTeX, không dấu `< >`. Tiêu đề mục là chữ in hoa thường, **không** dùng
  chữ đậm Unicode (YouTube hiển thị sai dấu tiếng Việt).
- Câu đầu (dưới 150 ký tự) có từ khoá và vấn đề bài học giải quyết. Các mục: tổng quan, mục tiêu, 10 kiến thức
  trọng tâm (đánh số 1–10 ở mỗi phần), mốc thời gian, tạm dừng tự làm, cách học, câu hỏi tự kiểm tra, nguồn SGK,
  lời kêu gọi đăng ký và bình luận, 8–10 hashtag trên một dòng. Hai phần cùng cấu trúc, phần 2 nối tiếp phần 1.
- **Không** thêm khối liên hệ (đã để trong Upload Defaults của YouTube), link chéo, playlist, tài liệu hay dòng
  "(Đang cập nhật)".
- Mốc thời gian viết `{{k}}` (k = số màn hình, khoá trong `moc_slide.json`); `github/mo_ta.py` điền giờ thật sau
  khi dựng. Mốc đầu `{{<màn hình đầu>}}` thành 0:00; mỗi mốc cách nhau ít nhất 10 giây.

Giọng: bài theo PPT mặc định `ai_nam`, không hỏi lại sau mỗi video (vẫn chờ duyệt lời đọc). Bài khác chưa rõ giọng thì hỏi tự thu âm hay giọng AI. Giọng Vbee tốn credit thì nói rõ và chờ đồng ý.

Nếu kho có `.github/workflows/dung_video.yml`, người dùng tự làm được trên GitHub: chọn `giong` là `thu_am` (tin nhắn thoại gửi bot Telegram) hoặc `ai_nu`, `ai_nam` (edge-tts). Bài mới muốn dựng trên GitHub phải được thêm vào `github/bai.json` và vào `inputs.video.options` của workflow này, rồi chạy workflow để gửi vào Telegram.

## 7. Khi đăng

Gợi ý người dùng gắn nhãn giọng AI trên YouTube và Facebook, và kiểm tra gói giọng đọc có cho dùng thương mại không. Chính sách thay đổi, nên tra lại khi được hỏi.

**Luôn dựng với `--disable_caching`** (hoặc `config.disable_caching = True`): Manim lấy cảnh từ bộ đệm thì bỏ luôn âm thanh thêm ngay sau đó, làm mất giọng từng đoạn dài.
