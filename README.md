# Game 2048 — Python & Tkinter

Ứng dụng trò chơi trí tuệ **2048** được phát triển bằng ngôn ngữ **Python** và thư viện giao diện đồ họa chuẩn **Tkinter**, thực hiện trong khuôn khổ chủ đề **5.1 - Lập trình giao diện GUI cơ bản bằng Tkinter**.

## 1. Giới thiệu tổng quan

Trò chơi diễn ra trên lưới vuông kích thước 4x4 . Người chơi điều khiển các ô số trượt theo 4 hướng để gộp các ô có cùng giá trị (lũy thừa của 2) nhằm tạo ra ô **2048** và đạt điểm số cao nhất có thể.

Dự án tập trung vào:
- Thiết kế giao diện Desktop bằng các widget cơ bản của Tkinter (`Tk`, `Frame`, `Label`, `Button`, `messagebox`).
- Xử lý sự kiện bàn phím (`bind("<Key>", ...)`).
- Tách biệt phần xử lý logic ma trận với phần hiển thị giao diện.

## 2. Tính năng chính

- **Giao diện lưới $4 \times 4$ trực quan:** Màu nền và màu chữ tự động thay đổi theo từng giá trị ô (`2`, `4`, `8`, ..., `2048`).
- **Điều khiển linh hoạt:** Hỗ trợ cả 4 phím mũi tên (`Up`, `Down`, `Left`, `Right`) và tổ hợp phím `W / A / S / D`.
- **Hệ thống tính điểm & lưu kỷ lục:** Hiển thị điểm hiện tại (`SCORE`) và tự động lưu điểm cao nhất vào tệp `highscore.txt`.
- **Chơi lại nhanh:** Nút **New Game** cho phép đặt lại bàn cờ và điểm số bất kỳ lúc nào.
- **Kiểm tra trạng thái trò chơi:** Thông báo khi đạt ô `2048` (vẫn có thể tiếp tục chơi) hoặc khi hết nước đi hợp lệ (`Game Over`).

## 3. Cấu trúc thư mục dự án

```text
game-2048-tkinter/
├── main.py            # Mã nguồn chính xử lý logic và giao diện Tkinter
├── highscore.txt      # Tệp lưu điểm cao nhất (tự tạo khi ghi điểm kỷ lục)
├── README.md          # Tài liệu mô tả và hướng dẫn sử dụng dự án
