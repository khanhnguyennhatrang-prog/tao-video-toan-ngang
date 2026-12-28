# Bàn giao b9 - Tổng và hiệu của hai vectơ

Ngày 28/12/2026. Nhánh `claude/practical-franklin-98qhgj`, chưa gộp vào `main`.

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

## Còn chờ
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, không tải được bản cuối).
- Bài tiếp theo: Bài 10, Tích của một vectơ với một số.
