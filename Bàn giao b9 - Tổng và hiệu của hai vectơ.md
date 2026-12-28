# Bàn giao b9 - Tổng và hiệu của hai vectơ

Ngày 28/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Mở phiên mới
Gửi PPTX hoặc đề và ghi:

> Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 9, theo PPT 18 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, dừng 2 giây trước lời giải.

| Phần | Slide | Run | Dung lượng |
|---|---|---|---|
| 1 (`tong_hieu_p1`) | 1–9 | 52305058137 | khoảng 21 MB |
| 2 (`tong_hieu_p2`) | 10–18 | 52305060946 | khoảng 22 MB |

Hai run thành công. Run phần 2 có một lần mất kết nối khi gửi Telegram rồi gửi lại.

## Khác với slide
- Câu "Gợi ý" do Claude viết thêm; đề Ví dụ 4 viết theo tình huống mở đầu; Ví dụ 3 thêm "Chứng minh".
- Hình chứa đáp án (Ví dụ 1, Luyện tập 1, bài 4.7, hình 4.17) chỉ hiện khi đọc lời giải.
- Trang 15 tách hai màn hình. Cắt lại hình trang 6, vẽ lại nhãn v_r ở hình 4.17.
- "Em có biết?" (trang 11): GA1 + ... + GAn = 0 là trọng tâm của các đỉnh; với tấm mỏng đồng chất từ 4 cạnh nói chung không đúng. Giữ theo slide.

## Tệp
- `bai_hoc/tong_hieu.py`, `bai_hoc/hinh_tong_hieu/`, `bai_hoc/loi_doc_tong_hieu_p1_toan10.md`, `..._p2_toan10.md`.
- `khung_ppt.py`: `trang_bia` nhận thêm `cum_muc_tieu`.

## Skill đã cập nhật
- `SKILL.md`: tách trang nhiều bài; hình có mũi tên kết quả chỉ hiện khi giải; thẻ giải vẽ đè thẻ đề và cách xem trạng thái đề; số có dấu cách bị ngắt dòng; kiểm tra ảnh cắt bị xén; không tải được Artifacts; gửi Telegram trùng.
- `references/khung_ppt.md`: tham số `cum_muc_tieu` của `trang_bia`.

## Còn chờ
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, không tải được bản cuối).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Việc của các bài trước xem trong `BAN_GIAO.md`.
- Bài tiếp theo: Bài 10, Tích của một vectơ với một số.
