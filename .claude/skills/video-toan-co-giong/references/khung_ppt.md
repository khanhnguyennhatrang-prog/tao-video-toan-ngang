# Bảng tra khung_ppt.py (đọc tệp này, không đọc mã khung)

Toạ độ: ô `o = (x, y, rộng, cao)` tính bằng pt của slide (960 x 540), đúng số `trich_pptx.py` in ra.
`pt(*o)` đổi sang px 1280 x 720; các hàm ghi "px" nhận số đã đổi.

Font: tiêu đề Open Sans, chữ Liberation Sans (Arial), công thức Caladea (Cambria) tự nhận; chữ trong thẻ canh sát trên. Chi tiết ở SKILL.md.

## Tệp bài

```python
from khung_ppt import *
cai_dat(ten_chay="Toán 10 – Kết nối tri thức  |  Bài N: Tên", chan="Bài giảng điện tử Toán 10  •  Chương ...",
        so_trang=14, hinh="hinh_<bai>")   # chân trang tối đa khoảng 80 ký tự, dài hơn là xuống dòng

def s2():                                   # mỗi màn hình một hàm, trả về [(đoạn, cụm, phần tử)]
    ev = [(0, "Phần một", khung(2, "HOẠT ĐỘNG ...", "Tiêu đề", XANH))]
    ev += the((40, 94, 434, 248), "HĐ1", XANH, [(0, "Câu a", "a) ..."), (0, "Gợi ý", GY + "...")], 20)
    return ev

class TenBai(BaiGiang):
    slide, so_doan = [s1, s2], [1, 3]       # số đoạn lời của từng màn hình
    loi_doc, giong = "loi_doc_<bai>.md", "giong_<bai>"
    bia, ket = True, None                   # chia hai video: phần 1 ket=False; phần 2 bia=False, ket=True
    trang_dau = 1                           # chia theo trang: số trang của slide đầu (phần 2)
    hieu_ung = False                        # âm thanh chuyển cảnh, chuyển câu
```

- `đoạn`: thứ tự đoạn lời trong màn hình (từ 0). `cụm`: chữ có trong đoạn lời, phần tử hiện lúc đọc tới đó.
- Lời giải có căn: "bình phương" thường xuất hiện sớm ("hai trăm bình phương"), cụm cho bước bình phương phải dài hơn ("Bình phương, thu gọn").
- Cụm khớp lần xuất hiện **đầu tiên**, không phân biệt hoa thường: "Hệ b" khớp cả "hệ bất". Dùng cụm dài hơn
  ("Hệ b:") hoặc `("cụm", vị_trí_bắt_đầu_tìm)`.
- Phần tử thêm sau vẽ đè lên phần tử thêm trước.
- Nhiều thẻ quá thì tách hai màn hình, giữ nguyên số trang.

## Khối ghép sẵn

| Hàm | Việc |
|---|---|
| `khung(so, nhan_hd, ten, mau)` | khung slide: nhãn hoạt động, tiêu đề, chân trang |
| `the(o, ten, mau, [(đoạn, cụm, chữ)], co=22)` | thẻ; chữ tự nhỏ lại cho vừa |
| `de_giai(d, o_de, ten, [(cụm, chữ)], o_giai, [(cụm, chữ)], mau, ten_giai, co)` | thẻ đề (đoạn d) + thẻ giải (đoạn d+1) |
| `buoc(y, cao, [(cụm, chữ)]*3, d=0, co=19)` | ba thẻ BƯỚC có mũi tên |
| `trac_nghiem([(đề, gợi ý, [4 p.án], đáp án 0-3, giải, cụm đề, cụm giải)]*2)` | trang 2 câu, đoạn 0-3 |
| `trang_bia(chuong, so_bai, ten, nguon, [4 mục tiêu], anh_bia, cum_chuong, cum_bai, cum_muc_tieu=None)` | trang bìa, 1 đoạn; lời đọc không có "Mục tiêu một…" thì truyền 4 cụm vào `cum_muc_tieu` |
| `trang_ket([(cụm, chữ)])` | trang dặn dò + cảm ơn, 1 đoạn |
| `hinh_o(đoạn, cụm, tep, o)` | khung trắng + ảnh, trả một sự kiện (thêm bằng `ev.append`) |
| `bang_giai(d, (x, y, [cột]), đầu, [(cụm đề, cụm giải, [ô])], số_cột_đề, co, mau, cao)` | pt; bảng có đáp án: cột đề hiện ở đoạn d, ô đáp án hiện ở đoạn d + 1 |
| `so_do(gốc, [(cụm, tên, màu, [dòng])] * 3 hoặc 4, cụm_gốc)` | sơ đồ tổng kết: ô gốc, các thẻ, mũi tên (cộng thêm `khung`) |
| `hinh(tep, o)` | ảnh `hinh/<tep>.png` vào ô o |
| `bang(x, y, cột, đầu, hàng, co=20, cao=None, mau)` | px; trả `(tiêu_đề, [[(nền, chữ)...]...])`, không tự co |
| `khoi(chữ, co, rộng, mau, dam)` + `dat(khối, x, y)` | px; đoạn chữ tự xuống dòng |
| `hop(x,y,w,h,vien,nen)`, `nhan(chữ,x,y,mau,co)`, `chu(chữ,x,y,co,mau,dam)`, `khung_hinh(o)` | hình nhỏ |
| `tron`, `bau_duc`, `ven`, `truc` | hình tròn, elip, biểu đồ Ven, trục số |

Màu: `XANH NGOC CAM TIM LUC DO MUC XAM VANG`. Tô chữ: `{r:..} {g:..} {b:..} {o:..} {n:..} {t:..}`.
Vectơ: `⟨AB⟩` vẽ mũi tên trên đầu; `⟨v_a⟩` thêm chỉ số dưới (một ký tự).

`trac_nghiem` tự thu chữ khi đề dài hai dòng hoặc phương án không vừa một dòng.

Chỉ số dưới `{_:IBC}`, mũ góc `{^:BMC}`, căn có gạch trên `{c:500 + 200{c:2}}`.
**Mọi tên góc phải có mũ** (`cos {^:A}`, `{^:B} = 40°`), xem quy ước trong `SKILL.md`. Trước khi chạy workflow,
tìm trong tệp bài các chỗ còn thiếu: `grep -nE "góc [A-Z]|(sin|cos|tan|cot) [A-Z]|\b[A-Z] = [0-9]+°" <bai>.py`.

Gạch ngang trên đầu (số đúng) `{~:a}`, căn bậc ba `{k:7}`.

Phân số: `{f:tử|mẫu}` (lồng và tô màu được). Khung vẽ hai tầng, thẻ không đủ chỗ mới tự gộp `tử/mẫu` và in
`GỘP phân số`; gặp dòng đó thì nới thẻ hoặc tách màn hình trước khi chịu gộp.

Hệ phương trình có ngoặc nhọn: `{h:x = 5|y = 0}`. Vectơ i, j viết `⟨ı⟩`, `⟨ȷ⟩`.

Hình vẽ sẵn đáp án: xoá nét đó khỏi bản sao PPTX (nhãn công thức nằm trong `mc:AlternateContent`, python-pptx không thấy), chạy lại `cat_hinh.py` để ra bản `_de` cùng khung cắt.
Cách làm (Bài 20): liệt kê shape trong nhóm "Hình vẽ" (`shape_id`, vị trí); xoá theo `cNvPr id` trên `slide.shapes._spTree`; nhãn thì
xoá `AlternateContent` nằm trong `grpSp` có chữ `m:t` cần bỏ. Xuất `cat_hinh.py` ra thư mục tạm, chép sang `h<slide>_de.png`.
Bài 22: xoá nhiều hình một lượt bằng cách duyệt con trực tiếp của mọi `p:grpSp` trên `_spTree`, bỏ phần tử có
`cNvPr id` đầu tiên nằm trong danh sách (được cả `sp` lẫn `AlternateContent`), rồi `assert` đã xoá đủ id.
`bai()` trong `bai_hoc/duong_thang.py` nhận `anh=(tệp đề, tệp giải)` và tự đổi hình ở đoạn giải.

`trac_nghiem` cần đúng hai câu. Trang chỉ có một câu bốn phương án (cùng bài tập khác): tự vẽ, mẫu `s12` trong `bai_hoc/tich_vo_huong.py`.

Trắc nghiệm: đoạn đề có "Gợi ý" và "A, "; đoạn đáp án mở đầu "Đáp án. Chọn ..." (thiếu "Chọn" thì đáp án
hiện ngay đầu đoạn). Cụm có nhiều cách viết thì ghi "A|B".

Đoạn lời ngay trước đoạn mở đầu bằng "Lời giải", "Đáp án", "Đáp số" được dừng 2 giây.

Đồ thị, miền nghiệm tự vẽ: hàm `mp()` trong `bai_hoc/bpt_hai_an.py`.

Kí hiệu Hy Lạp (π, δ, Δ) muốn ra font công thức, hoặc chữ hoa là tên ("dây chuyền A") không được in nghiêng:
chỉnh `khung_ppt._BIEN`, `khung_ppt.khoang_nghieng` ngay trong tệp bài (mẫu đầu `bai_hoc/sai_so.py`), không sửa khung.

## Lệnh

```bash
python3 <skill>/scripts/trich_pptx.py bai.pptx <tạm>/anh          # chữ và ô của từng slide
python3 <skill>/scripts/cat_hinh.py bai.pptx bai_hoc/hinh_<bai>  # cắt mọi "Khung hình", "Khung <số>", bỏ lề trắng
python <skill>/scripts/xem_thu.py <bai>.py <Lop> loi_doc.md giong_<bai> <tạm>/thu 3,7   # chạy trong bai_hoc
```

`xem_thu.py` báo `GỘP phân số`, `TRÀN` (chữ quá ô) và `SAI THỨ TỰ` (dòng trong thẻ hiện trước dòng trên). Số sau cùng là
`trang_dau` + thứ tự hàm trong `slide` (đếm từ 0): thường trùng số trang, nhưng lệch sau khi tách một trang
thành hai màn hình. Không khớp màn hình nào thì script báo lỗi `StopIteration`.

## Bố cục đã dùng được (mẫu: `bai_hoc/gtg.py`)

- Một bài: hình trái `(40,94,362,407)`, đề và lời giải bên phải rộng 506: hàm `vi_du` trong `gtg.py`.
- Slide chỉ có lời giải, thiếu đề: tách thành hai màn hình cùng số trang (`s12a`, `s12b`).
- Đo đạc nhiều bước: hàng trên hình, đề, "vì sao"; hàng dưới bốn thẻ BƯỚC (`s7`).
- Sơ đồ tổng kết kèm "Em có biết?": `so_do` cao cố định nên không còn chỗ, tự ghép bằng `the` + `Arrow` (`s14`).

## Lỗi không được báo `TRÀN`, phải nhìn ảnh

- Nhãn sát mép hình đồ thị bị cắt mất ký tự cuối (Bài 19: mất ")" của "y = √(...)"): mở ảnh cắt ở cỡ gốc, vẽ bù bằng PIL (mẫu `bai_hoc/hinh_quy_ve/ve_lai.py`).
- Bảng ba cột có phương trình ở cột giữa: để cột giữa khoảng 340 pt, hẹp hơn thì phân số bị rớt xuống dòng (`s10` trong `bai_hoc/quy_ve.py`).
- Hệ số `e`, `f` và tích `ex`, `dx` không tự in nghiêng: ghi đè `khoang_nghieng` (mẫu đầu `bai_hoc/quy_ve.py`).

- Tiêu đề quá khoảng 50 ký tự chạm logo góc phải: bỏ bớt "(SGK trang …)".
- Nhãn thẻ dài tràn khỏi thẻ hẹp (rộng 285 pt chỉ vừa khoảng 22 chữ hoa).
- `so_do` 4 thẻ: tên thẻ tối đa khoảng 18 chữ ("TRUNG ĐIỂM, TRỌNG TÂM" bị tràn).
- Dòng `nguon` ở trang bìa dài quá bị rớt xuống dòng.
- Chữ bị in nghiêng nhầm: "V" trong "Chương V" ở chân trang, "A", "B" là tên lớp, "IQ", "VFF". Ngược lại `n`, `m` không có
  sẵn trong danh sách biến. Ghi đè trong tệp bài (mẫu đầu `bai_hoc/xu_the.py`), không sửa khung.
- Chữ bị đứng thẳng: tích viết liền `ax`, `bx`, `gt` (nhất là trước `²`), `4ac`. Ghi đè `khoang_nghieng` trong tệp bài (mẫu đầu `bai_hoc/bac_hai.py`); trong regex `²` được tính là chữ cái.
- Tên hàm `f(x)`, `g(x)`, tham số `m` (và `m` đơn vị như "48 m²" phải đứng thẳng), `x⁴`, `ac` trong "b′² − ac": ghi đè `khoang_nghieng` (mẫu đầu `bai_hoc/tam_thuc.py`).
- Thẻ thấp (khoảng 80 pt) chứa hai dòng: chữ bị thu nhỏ tí mà không báo `TRÀN`. Gộp thành một chuỗi hoặc nới thẻ.
- Tên bài ở trang bìa rớt một chữ xuống dòng ("... BẬC / HAI"): nối hai chữ cuối bằng `\u00a0`; muốn ngắt đúng như PPT thì chèn `\n` vào tên.
- Ghi đè `khoang_nghieng` mà hai mẫu khớp chồng lên nhau thì Manim dừng với `Ambiguous style ... 'slant'`:
  chỉ thêm khoảng chưa đè lên khoảng đã có (mẫu `_them` trong `bai_hoc/vi_tri.py`).
- Toạ độ điểm và đường gióng trên hình có thể chính là đáp án (Bài 21, HĐ1: "M(1;2)"): làm bản `_de`.
- Ảnh cắt từ hình vẽ bằng shape có nhãn chồng lên nhau hoặc lên nét ("−1" đè "O"): vẽ lại bằng PIL, lưu script trong thư mục hình (mẫu `bai_hoc/hinh_tam_thuc/ve_lai.py`), chạy lại sau mỗi lần `cat_hinh.py`.
- Đơn vị "°C", "°F", "độ C" bị in nghiêng như biến; "a" trong "Hình 7.2a" cũng vậy. Vectơ `⟨n_d⟩` được dò thành "nd" (đứng thẳng).
  Ghi đè `khoang_nghieng` (mẫu đầu `bai_hoc/duong_thang.py`).
- Thẻ giải bị thu chữ rất nhỏ (nhiều phân số) mà không báo `TRÀN`: thu hẹp hình còn khoảng 250 pt, hạ thẻ đề, gộp hai dòng ngắn.
- Ảnh cắt đã có sẵn chú thích (chân dung, "Hình 5.3a") thì đừng viết thêm chú thích.

- Giá trị tuyệt đối trong tử phân số đụng dấu `|` ngăn tử và mẫu: ghi đè `chia_phan_so` để ngăn bằng `¦` (mẫu đầu `bai_hoc/vi_tri.py`).
- Hình cắt có nhãn "α_Δ" (mất chỉ số dưới): vẽ lại bằng PIL (mẫu `bai_hoc/hinh_vi_tri/ve_lai.py`).

## Bảng xét dấu

Hàm `xet_dau((x, y, rộng), "a", "b", "f(x)", "+−+")` trong `bai_hoc/tam_thuc.py` (toạ độ pt): hai nghiệm, ba dấu, hiện nguyên khối.

## Bảng không có dòng tiêu đề

`bang` cần dòng tiêu đề; lưới số trần (điểm của một lớp) dùng hàm `luoi()` trong `bai_hoc/xu_the.py`.
- Biến `s` (độ lệch chuẩn) không có sẵn trong danh sách biến: thêm như `n`, `m` (mẫu `bai_hoc/phan_tan.py`).
- Chữ "Δ_Q" nằm trong hình cắt: vẽ đè bằng PIL. Caladea thiếu chữ Δ (ra ô vuông), dùng DejaVu Serif nghiêng cho Δ.
- Tập nghiệm có phân số trong chữ tô màu viết `{r:S = {{f:4|3}}}`, đừng ghép rời `{r:{}{f:..}{r:}}` (ra "{}4/3").
- "πx", "πy" (và "πx²") bị đứng thẳng, sai font: thêm `π[xy]` vào phần ghi đè `khoang_nghieng` (mẫu đầu `bai_hoc/duong_tron.py`).
- Bảng kín trang mà còn phải đọc gợi ý: thu `cao` của hàng, đặt thẻ gợi ý không nhãn dưới bảng: `the((40, 430, 881, 71), "", ...)` (mẫu `s12`, `s13` trong `bai_hoc/duong_tron.py`).
- Bảng tổng kết nhiều cột mà lời đọc đi theo hàng: dựng bằng `bang`, mỗi ô một sự kiện `VGroup(*ô)`; cụm lặp lại ("elip",
  "Tiêu cự") thì truyền `(cụm, vi_tri(đoạn_đọc, mốc_đầu_hàng))` (mẫu `s22` trong `bai_hoc/conic.py`).
- Thẻ có chữ "Chọn ..." thì điểm "A, " phía sau bị đứng thẳng (khung tưởng là phương án trắc nghiệm): thêm khoảng đó
  trong `khoang_nghieng` của tệp bài (mẫu đầu `bai_hoc/conic.py`).
- Trong thẻ, chỉ số dưới viết `F{_:1}`; lời đọc vẫn viết `[F₁|ép một]`, chữ chạy tự khớp.
- Hình trục toạ độ có nhãn "y" đè lên số ở đỉnh elip: tô trắng rồi viết lại hai nhãn hai bên trục (mẫu `bai_hoc/hinh_conic/ve_lai.py`).
- Dấu nhân giữa hai số (`3·2`) vẽ bằng Caladea quá sát, trông như "32": ghi đè `ve_dong` để chèn `\u200a` hai bên `·` (mẫu `_thoang` trong `bai_hoc/dem.py`).
- Mã ghế, mã tàu, mật khẩu ("SE7", "a7", "k05", "Z2") và chữ sau "câu", "từ", "đến" ("câu b", "từ a đến z") bị in nghiêng như biến: loại các khoảng đó trong `khoang_nghieng` của tệp bài (mẫu `_them` trong `bai_hoc/dem.py`).
- Mốc `("cụm", vị_trí)` chỉ nhận vị trí là số; viết `("Có", "cụm đứng trước")` thì `kiem_cum.py` dừng với `TypeError: slice indices`. Dùng cụm dài hơn, duy nhất trong đoạn đọc ("Có ba nhân").
- Công thức bị ngắt giữa hai dòng ("... là 2 / + 3 = 5"): nối bằng dấu cách không ngắt `\u00a0`.
- `bang`, `bang_giai` có phân số hai tầng cao hơn `cao` đã đặt và đè lên thẻ bên dưới mà không báo `TRÀN` (chỉ báo khi quá mép slide): nhìn ảnh, kéo bảng lên và thu thẻ phía trên (mẫu `s14` trong `bai_hoc/dem.py`).
