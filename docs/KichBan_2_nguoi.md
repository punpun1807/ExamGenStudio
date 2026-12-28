# Kịch bản trình bày ExamGen Studio

Thời lượng dự kiến 4 phút 40 giây. Hai người luân phiên nói, kết hợp slide và thao tác trực tiếp trên web. Kịch bản dành cho buổi trình bày sản phẩm, không có phần hỏi đáp bảo vệ.

## Chuẩn bị

- Mở bộ slide và website ExamGen Studio ở hai cửa sổ. Chạy `run.cmd` nếu website chưa hoạt động, rồi mở `http://127.0.0.1:8765/`.
- Giữ cấu hình mặc định ở trang Tạo đề thi. Sau khi sinh đề, dùng chính kỳ thi vừa tạo cho tất cả bước tiếp theo.
- Ca kiểm chứng dùng đề 12 câu. Nút Tạo phiếu mẫu tạo dòng SV001 có đủ 12 đáp án đúng.
- Người 1 nói phần giải thích. Người 2 thao tác và đọc kết quả. Có thể đổi vai nếu chỉ một máy điều khiển.

## 0:00–0:25 · Slide 1 và 2 · Giới thiệu

**Người 1**  
“Nhóm em giới thiệu ExamGen Studio, ứng dụng hỗ trợ tạo mã đề trắc nghiệm và bố trí phòng thi. Hôm nay nhóm sẽ đi qua một kỳ thi từ lúc chọn câu hỏi đến khi chấm và phân tích kết quả.”

**Người 2**  
“Em mở trang Tổng quan. Số liệu trên đây lấy từ cơ sở dữ liệu hiện tại. Ngân hàng mẫu có 3.000 câu hỏi để nhóm chọn khi tạo đề.”

*Thao tác mở Tổng quan, sau đó chọn Ngân hàng câu hỏi và chỉ bộ lọc chủ đề, mức độ.*

## 0:25–1:20 · Slide 3 · Tạo đề

**Người 2**  
“Ở trang Tạo đề thi, em giữ ma trận mặc định. Có ba chủ đề, mỗi chủ đề lấy hai câu ở mỗi mức độ. Tổng cộng mỗi mã có 12 câu. Em chọn bốn mã và ngưỡng Hamming tối thiểu là 3.”

*Bấm Sinh mã đề.*

**Người 1**  
“Hệ thống dùng Fisher–Yates để trộn thứ tự câu hỏi và các phương án. Mỗi mã lưu lại thứ tự cùng đáp án tương ứng để có thể chấm đúng sau này.”

## 1:20–1:50 · Slide 4 · Kiểm tra Hamming

**Người 1**  
“Khoảng cách Hamming đếm số vị trí khác nhau giữa hai hoán vị. Trên slide, hai hàng minh họa khác nhau cả bốn vị trí nên khoảng cách bằng 4.”

**Người 2**  
“Trên web, bảng vừa hiện là kết quả của các mã mới sinh. Đường chéo bằng 0 vì mỗi mã so với chính nó. Các cặp còn lại đều đạt ngưỡng 3 đã nhập.”

*Chỉ một ô ngoài đường chéo và giá trị nhỏ nhất thực tế trên web.*

## 1:50–2:30 · Slide 5 · Bố trí ghế

**Người 1**  
“Mỗi ghế là một đỉnh của đồ thị. Hai ghế kề ngang, dọc hoặc chéo được nối với nhau. DSATUR gán mã để các ghế kề nhận mã khác nhau.”

*Người 2 mở Sơ đồ phòng thi, giữ 4 hàng và 6 cột, bấm Xếp ghế DSATUR.*

**Người 2**  
“Sơ đồ có 24 vị trí. Em chỉ hai ghế cạnh nhau và hai ghế chéo để đối chiếu mã. Nếu có ghế không sử dụng, em có thể nhập tọa độ vào ô Ghế trống. Danh sách cũng tải được dưới dạng CSV.”

## 2:30–3:30 · Slide 6 · Một ca kiểm chứng tính đúng

**Người 2**  
“Em mở Chấm bài và chọn Tạo phiếu mẫu. Dòng SV001 có 12 đáp án đúng theo mã đề 101. Để kiểm chứng, em đổi ba lựa chọn đầu của dòng này sang ba chữ khác, giữ nguyên chín lựa chọn còn lại.”

*Chỉ sửa dòng SV001 trong ô Nội dung CSV. Với mỗi chữ, chọn một chữ khác trong A, B, C, D. Ví dụ A đổi thành B, C đổi thành D, D đổi thành A. Giữ nguyên các dòng khác.*

**Người 1**  
“Ta biết trước kết quả. Ba câu sai, chín câu đúng trên tổng số 12 câu. Theo thang 10, điểm dự kiến là 9 chia 12 nhân 10, bằng 7,5.”

*Người 2 bấm Chấm bài, chỉ dòng SV001.*

**Người 2**  
“Dòng SV001 hiển thị 9 trên 12 và 7,50 điểm. Kết quả trùng với phép tính tay của ca kiểm chứng này.”

## 3:30–4:15 · Slide 7 · Phân tích IRT

**Người 1**  
“Mô hình IRT hai tham số mô tả xác suất trả lời đúng theo năng lực theta. Hệ số a thể hiện độ phân biệt, còn b là độ khó. Khi theta bằng b, xác suất trong mô hình bằng 0,5.”

*Người 2 mở Phân tích IRT, giữ 200 thí sinh, bấm Mô phỏng rồi Ước lượng EM. Chọn Xem ở một câu.*

**Người 2**  
“Bảng hiển thị tỷ lệ đúng và các tham số ước lượng. Đường màu xanh biểu diễn xác suất, đường màu cam biểu diễn thông tin đã chuẩn hóa để dễ quan sát.”

## 4:15–4:40 · Slide 8 · Kết thúc

**Người 1**  
“Trong thực nghiệm đã lưu, hệ thống sinh 24 mã với khoảng cách nhỏ nhất là 8. Cả 48 phiếu có điểm biết trước đều khớp khi kiểm thử.”

**Người 2**  
“Nhóm cũng đối chiếu IRT với mirt trên cùng dữ liệu mô phỏng gồm 2.000 thí sinh và 60 câu. Sai số RMSE của a khoảng 0,0314 và của b khoảng 0,0500. Nhóm em xin cảm ơn.”

## Nếu thao tác chậm

Giữ nguyên ca kiểm chứng ở slide 6. Có thể dùng kết quả phân tích đã lưu của một kỳ thi mẫu để minh họa slide 7. Các số trên slide 8 lấy từ `docs/results.md` và bộ thực nghiệm trong `docs/experiment-data/`.
