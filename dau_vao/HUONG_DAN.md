# Đưa tệp vào đây để có video

1. Soạn một tệp `.txt` theo mẫu `dau_vao/mau.txt`, đặt tên không dấu, ví dụ `bai1.txt`.
2. Trên GitHub, mở thư mục `dau_vao` → **Add file → Upload files** → kéo tệp vào → **Commit changes** (vào `main`).
3. Chờ vài phút. Video được gửi vào bot Telegram và lưu ở **Actions → Artifacts** (14 ngày).

## Cách viết tệp

| Dòng | Ý nghĩa |
|---|---|
| `# Tên bài` | Tiêu đề (dòng đầu tiên) |
| Dòng thường | Lời đọc (giọng nữ AI). Viết công thức bằng chữ: "cốt an pha bằng một phần hai" |
| `> chữ` | Chữ hiện trên màn hình |
| `$ \cos\alpha = \frac{1}{2} $` | Công thức LaTeX hiện trên màn hình. Không viết tiếng Việt có dấu trong `$` |
| Dòng trống | Sang đoạn mới (xóa màn hình) |

Đoạn không có dòng `>` hay `$` thì màn hình hiện chính lời đọc. Mỗi đoạn nên có tối đa 5–6 dòng hiện.

## Nhạc nền và dừng 2 giây

- Mọi video tự động đều có nhạc nền nhẹ (tự tổng hợp, không vướng bản quyền).
- Video dừng 2 giây trước lời giải. Đề `ex_test` được dừng sẵn.
- Với `.txt`, `.pdf`, `.tex` có `%doc:`: để đề và lời giải ở **hai đoạn riêng**, đoạn giải mở đầu bằng "Lời giải", "Đáp án" hoặc "Đáp số".

## Tệp `.pdf`

Tải **hai tệp cùng tên** vào `dau_vao/` trong một lần: `bai1.pdf` và `bai1.txt` (lời đọc).

- Đoạn thứ 1 trong `.txt` đọc cho trang 1, đoạn thứ 2 cho trang 2... Các đoạn cách nhau một dòng trống.
- Trang không muốn đưa vào video: ghi một đoạn chỉ có dấu `-`.
- Số đoạn phải bằng số trang, nếu không bot báo lỗi.
- Trang ngang (slide) đẹp nhất. Trang dọc A4 được cuộn từ trên xuống trong lúc đọc.

## Đề dạng `ex_test`

Tệp `.tex` có `\begin{ex}` và **không có** dòng `%doc:` được tự làm thành video, không cần sửa gì.

- Mỗi câu gồm hai cảnh: đề bài, rồi đáp án và lời giải.
- Nhận `\choice`, `\choiceTF`, `\choiceTFt`, `\shortans`, `\loigiai`, `itemchoice`, hình TikZ.
- Lời đọc được tự chuyển từ công thức sang tiếng Việt. Hãy nghe lại: công thức lạ có thể đọc chưa đúng.
- Dùng lệnh riêng khai báo ở tệp khác thì sẽ lỗi.

## Tệp `.tex`

Cũng tải vào `dau_vao/` như trên (mẫu: `dau_vao/mau_tex.tex`). Lời đọc ghi ở các dòng bắt đầu bằng `%doc:`; LaTeX bỏ qua các dòng này.

- **Beamer:** mỗi `frame` có `%doc:` là một đoạn; frame không có `%doc:` bị bỏ qua. Nên dùng `aspectratio=169`.
- **Tài liệu thường:** mỗi cụm `%doc:` mở một đoạn, hiện phần LaTeX ngay sau đó. Đặt `%doc:` ngoài các môi trường (`align`, `itemize`, `tikzpicture`...).
- Hình TikZ được hiện. Ảnh chèn bằng `\includegraphics` thì tải ảnh vào `dau_vao/` cùng lúc.
- Gói không có trong TeX Live (ví dụ `ex_test`) sẽ báo lỗi; bot gửi tin báo.

Tệp `.txt` chỉ có chữ và công thức, không có hình vẽ. Công cụ không kiểm tra toán: hãy đọc lại trước khi đăng.
