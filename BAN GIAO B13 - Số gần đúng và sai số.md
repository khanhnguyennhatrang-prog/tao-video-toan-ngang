# BAN GIAO B13 - Số gần đúng và sai số

Ngày 29/12/2026. Kho `tao-video-toan-ngang`, đã gộp vào `main`.

## Đã làm
Toán 10 (Kết nối tri thức), Bài 13, theo PPT 17 slide, chia hai video, 720p, giọng `ai_nam`, nhạc nền, âm thanh hiệu ứng, dừng 2 giây trước lời giải. Lời đọc đã được duyệt.

| Phần | Slide | Run | Dung lượng |
|---|---|---|---|
| 1 (`sai_so_p1`) | 1–8 | 52510496456 | khoảng 21 MB |
| 2 (`sai_so_p2`) | 9–17 | 52510499680 | khoảng 24 MB |

Hai run thành công, đã gửi Telegram. Phần 2 có lần gửi mất kết nối rồi thử lại: **có thể bị gửi trùng**.

## Khác với slide
- Câu "Gợi ý" do Claude viết thêm; ô "Gợi ý" ở slide 2 đổi thành "Trả lời".
- Slide 8 tách hai màn hình (cùng số trang) để Luyện tập 3 viết phân số hai tầng.
- Số hoạt động ở slide 12, 13, 14 là 3, 4, 3: giữ theo slide.

## Tệp
- `bai_hoc/sai_so.py`, `bai_hoc/hinh_sai_so/`.
- `bai_hoc/loi_doc_sai_so_p1_toan10.md`, `..._p2_toan10.md`.
- `khung_ppt.py` thêm: gạch trên đầu `{~:a}`, căn bậc ba `{k:7}`.

## Cập nhật sau khi dựng video
- Skill: ô "Gợi ý" chứa đáp án; kí hiệu số đúng, sai số và cách đọc; thẻ thấp thì tách màn hình; số hàng nghìn không ngắt dòng; kí hiệu Hy Lạp và tên in đứng.
- `xem_thu.py` báo thêm `GỘP phân số` (trước đó không hiện).
- `trang_bia` tự thu nhỏ tên chương dài để không chạm logo (bài cũ có tên chương ngắn không đổi).

## Còn chờ
- Video phần 1 đã gửi: ở trang bìa, nhãn chương chạm nhẹ chữ "Thầy Khánh Nguyên". Mã đã sửa, chưa dựng lại video.
- Xem và nghe hai video (Claude chỉ soát hình dựng thử, không xem bản cuối, không nghe được âm thanh).
- Khi đăng: gắn nhãn giọng AI; YouTube chọn "không dành cho trẻ em".
- Bài tiếp theo: Bài 14, Các số đặc trưng đo xu thế trung tâm.

## Mở phiên mới
Gửi PPTX và ghi: "Làm video ngang từ PPT này, giọng AI nam, theo quy ước trong kho."
