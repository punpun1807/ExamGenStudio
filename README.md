# ExamGen Studio

**Mã nguồn** [GitHub](https://github.com/punpun1807/ExamGenStudio)  
**Sản phẩm** Chờ triển khai trên Render  
**Ứng dụng máy tính** [Tải bản Windows](https://github.com/punpun1807/ExamGenStudio/releases/latest)


Ứng dụng demo đề tài 17 môn Toán rời rạc. Hệ thống sinh mã đề hoán vị, kiểm tra khoảng cách Hamming, bố trí ghế bằng DSATUR, chấm CSV và phân tích IRT 2PL.

## Mã nguồn

Backend dùng Python, FastAPI, SQLite và ReportLab. Giao diện dùng HTML, CSS và JavaScript.

## Web demo

Sau khi triển khai trên Render, mở địa chỉ `onrender.com` được hiển thị trong trang dịch vụ. Bản miễn phí có thể khởi động chậm khi không hoạt động và dữ liệu SQLite sẽ được tạo lại sau khi dịch vụ khởi động lại. Hãy dùng dữ liệu mẫu, tránh nhập dữ liệu thí sinh thật.

## Bản Windows

Tải `ExamGenStudio-Windows.zip` từ mục Releases khi bản phát hành đã được tạo. Giải nén toàn bộ, mở `Start_ExamGen.cmd` và giữ cửa sổ lệnh trong lúc dùng. Bản này dành cho Windows 64-bit.

## Chạy từ mã nguồn

Trên Windows, cài Python 3.11 trở lên rồi mở `run.cmd`. Trình duyệt mở tại `http://127.0.0.1:8765/`. Lần chạy đầu cần Internet để cài thư viện.

Trên macOS hoặc Linux, tạo môi trường ảo, cài `requirements.txt` rồi chạy `python launch.py`.

## Luồng demo

1. Mở Ngân hàng câu hỏi, xem bộ lọc chủ đề và mức độ.
2. Vào Tạo đề thi, giữ sáu ô ma trận bằng 2, số mã bằng 4 và Hamming tối thiểu bằng 3. Bấm Sinh mã đề.
3. Xem ma trận ở Kiểm tra mã đề, sau đó vào Sơ đồ phòng thi và bấm Xếp ghế DSATUR.
4. Vào Xuất PDF để tải đề và đáp án. Ở Chấm bài, tạo phiếu mẫu rồi chấm theo mã.
5. Vào Phân tích IRT, mô phỏng và ước lượng EM.

## Triển khai bản demo

Trong Render, tạo Blueprint từ kho GitHub này và dùng tệp `render.yaml`. Dockerfile cài thư viện và phông chữ tiếng Việt. Gói miễn phí phù hợp cho buổi demo với dữ liệu mẫu và có giới hạn lưu trữ như đã nêu trên.

## Tài liệu và kiểm thử

- Kịch bản một người và slide nằm trong `docs/KichBan_1_nguoi_web_8765.md` và `docs/slides_studio.html`.
- Chứng minh và kết quả thực nghiệm nằm trong `docs/algorithms.md` và `docs/results.md`.
- Chạy kiểm thử bằng `python -m pip install -r requirements-dev.txt` rồi `python -m pytest -q`.
