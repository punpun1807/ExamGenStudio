# Kịch bản video ExamGen Studio – Web 127.0.0.1:8765

**Một người trình bày và thao tác**  
**Slide đi kèm** `slides_studio.html` trong thư mục `ExamGenStudio/docs`  
**Web** http://127.0.0.1:8765/  
**Thời lượng dự kiến** 6–7 phút, tùy tốc độ thao tác

## Chuẩn bị

1. Mở slide và web ở hai tab dễ nhận biết. Nếu đang mở nhiều tab, bấm trực tiếp tab cần dùng. Nếu chỉ có hai tab, có thể dùng Ctrl + Tab.
2. Mở web, kiểm tra menu bên trái. Ma trận nằm ở **Tạo đề thi** (`#create`). Mục **Ngân hàng câu hỏi** (`#bank`) dùng để tìm và quản lý câu hỏi.
3. Để sẵn slide 1. Giữ cấu hình mặc định khi tạo đề gồm 4 mã, Hamming tối thiểu 3, hạt giống 42 và mỗi ô ma trận 2 câu.
4. Chuẩn bị ca tính tay 9 ÷ 12 × 10 = 7,5. Chỉ sửa phiếu mẫu của kỳ thi demo vừa tạo.

## 0:00–0:20 · Slide 1 · Giới thiệu

**Thao tác** Mở slide 1. Nhìn về phía người nghe.

**Lời nói** “Em chào thầy cô và các bạn. Em xin trình bày đề tài 17, ExamGen Studio. Hệ thống hỗ trợ sinh mã đề hoán vị, bố trí chỗ ngồi và chấm phiếu theo mã đề. Em sẽ demo một kỳ thi và kiểm tra một phiếu bằng phép tính tay.”

*Bấm mũi tên phải sang slide 2.*

## 0:20–0:45 · Slide 2 · Bài toán và ngân hàng

**Lời nói** “Khi tổ chức thi trắc nghiệm, ta cần thay đổi thứ tự câu và phương án, giữ đáp án tương ứng với từng mã. Ta cũng muốn các ghế kề nhau nhận mã khác nhau.”

*Chuyển sang tab web, bấm Ngân hàng câu hỏi bên trái nếu chưa ở trang này. Chỉ ô tìm kiếm, bộ lọc Chủ đề và Mức độ, bảng danh sách.*

**Lời nói** “Đây là ngân hàng câu hỏi. Em có thể tìm theo nội dung, lọc theo chủ đề và mức độ. Nút Thêm câu hỏi mở biểu mẫu, còn các nút ở từng dòng dùng để sửa hoặc xóa. Em giữ ngân hàng mẫu để demo.”

*Chuyển về slide, bấm sang slide 3. Sau đó trở lại web và bấm Tạo đề thi.*

## 0:45–1:40 · Slide 3 · Tạo đề và kiểm tra Hamming

**Thao tác** Trên web, nhìn phần Thông tin kỳ thi. Đặt tên **Demo đề tài 17**. Giữ Số mã đề = 4, Khoảng cách Hamming tối thiểu = 3 và Hạt giống ngẫu nhiên = 42.

**Lời nói** “Trong Tạo đề thi, phần Ma trận đề thi nằm bên dưới Thông tin kỳ thi. Sáu ô là ba chủ đề Số học, Tổ hợp, Đồ thị, mỗi chủ đề có hai mức Cơ bản và Vận dụng. Mỗi ô lấy hai câu, nên tổng là 12 câu.”

*Chỉ sáu ô và dòng Tổng cộng 12 câu. Bấm Sinh mã đề một lần. Web tự chuyển sang Kiểm tra mã đề.*

**Lời nói** “Fisher–Yates trộn thứ tự câu và phương án. Hệ thống kiểm tra Hamming bằng cách đếm số vị trí khác nhau trong thứ tự câu giữa hai mã. Trên slide, ABCD và CADB khác cả bốn vị trí.”

*Chỉ ma trận khoảng cách trên web, đường chéo và một ô ngoài đường chéo.*

**Lời nói** “Đường chéo bằng 0 vì mỗi mã so với chính nó. Khoảng cách nhỏ nhất của kỳ thi này là [đọc số đang hiện]. Em đối chiếu với ngưỡng 3 đã yêu cầu.”

*Nếu sinh chưa thành công, đọc thông báo và kiểm tra lại cấu hình trước khi nói kết quả.*

## 1:40–2:10 · Slide 4 · Hoán vị mất thứ tự

*Chuyển về slide 4, chỉ công thức. Sau đó trở lại web, cuộn xuống phần Công cụ hoán vị trên trang Kiểm tra mã đề.*

**Lời nói** “Hoán vị mất thứ tự là hoán vị không có phần tử nào giữ nguyên vị trí. Với bốn phần tử, có chín hoán vị như vậy.”

*Đặt Bậc hoán vị q = 4, giữ Khoảng cách d = 3 và Bậc Latin k = 4. Bấm Tính toán. Chỉ Dq, mẫu và bảng Latin.*

**Lời nói** “Công cụ cho kết quả Dq bằng 9 khi q bằng 4, cùng một mẫu mất thứ tự và hình vuông Latin. Khi sinh mã, hệ thống dùng ngưỡng Hamming đã đặt, nên không bắt buộc mọi cặp đều mất thứ tự.”

## 2:10–2:55 · Slide 5 · Bố trí ghế

*Chuyển về slide 5, rồi sang web, bấm Sơ đồ phòng thi. Kiểm tra Kỳ thi đang chọn là Demo đề tài 17.*

**Lời nói** “Mỗi ghế được xem là một đỉnh. Ghế kề ngang, dọc hoặc chéo được nối cạnh. DSATUR chọn đỉnh theo độ bão hòa màu để phân mã khác nhau cho các ghế kề.”

*Giữ Số hàng = 4, Số cột = 6, để trống Ghế trống. Bấm Xếp ghế DSATUR. Chờ sơ đồ hiện.*

**Lời nói** “Phòng có 24 vị trí. Em chỉ một cặp ghế ngang và một cặp ghế chéo. Các cặp này mang mã khác nhau. Nếu có ghế không dùng, có thể nhập tọa độ như 1,2 rồi xếp lại. Nút Tải CSV xuất danh sách ghế.”

*Chỉ các cặp trên sơ đồ thực tế và nút Tải CSV.*

## 2:55–4:30 · Slide 6 · Luồng sử dụng và ca kiểm chứng

*Chuyển về slide 6, chỉ luồng. Trở lại web, bấm Xuất PDF và kiểm tra kỳ thi đang chọn.*

**Lời nói** “Luồng chính đi từ ngân hàng đến tạo đề, kiểm tra mã, xếp ghế rồi chấm CSV. Ở Xuất PDF, em có thể chọn một mã hoặc tất cả mã và tải riêng đề thi, đáp án.”

*Chỉ hai nút Tải đề thi PDF và Tải đáp án PDF. Có thể bấm tải một tệp nếu muốn minh họa.*

*Bấm Chấm bài, kiểm tra Kỳ thi đang chọn. Chỉ ô Chọn tệp CSV và Nội dung CSV. Bấm Tạo phiếu mẫu, chờ nội dung hiện.*

**Lời nói** “Có thể chọn tệp CSV từ máy hoặc nhập nội dung ở đây. Em tạo phiếu mẫu. Dòng SV001 có đủ đáp án đúng của mã đề tương ứng. Để kiểm chứng, em sẽ đổi ba đáp án đầu của riêng dòng này.”

*Trong ô Nội dung CSV, tìm dòng SV001. Sau cột code, thay từng chữ ở Q1, Q2, Q3 bằng một chữ A–D khác với chữ đang có. Ví dụ A,C,D đổi thành B,D,A. Giữ nguyên mã đề, dấu phẩy và các đáp án còn lại.*

**Lời nói** “Ba câu đầu đã đổi sang đáp án sai, chín câu còn lại giữ nguyên. Em dự đoán đúng 9 trên 12 câu. Quy về thang 10, 9 chia 12 nhân 10 bằng 7,5 điểm.”

*Bấm Chấm bài. Chờ bảng Kết quả chấm, tìm SV001 và chỉ cột Câu đúng, Điểm / 10.*

**Lời nói** “Dòng SV001 hiển thị [đọc số câu đúng và điểm thực tế]. Nếu là 9 trên 12 và 7,50 điểm thì kết quả khớp phép tính tay. Hệ thống đối chiếu đáp án theo mã đề của từng phiếu.”

*Nếu kết quả khác, kiểm tra lại dòng SV001, số chữ đã sửa và kỳ thi đang chọn. Có thể bấm Tạo phiếu mẫu để làm lại từ đầu.*

## 4:30–5:15 · Slide 7 · Phân tích IRT

*Chuyển về slide 7, chỉ công thức. Trở lại web, bấm Phân tích IRT và kiểm tra kỳ thi đang chọn.*

**Lời nói** “IRT hai tham số mô tả xác suất trả lời đúng theo năng lực theta. Hệ số a biểu thị độ phân biệt, b biểu thị độ khó. Khi theta bằng b, xác suất đúng là 0,5.”

*Giữ Số thí sinh mô phỏng = 200. Bấm Mô phỏng, đợi thông báo hoàn tất rồi bấm Ước lượng EM. Khi bảng hiện, bấm Xem ở một câu.*

**Lời nói** “Em dùng 200 thí sinh mô phỏng để minh họa. Bảng hiển thị tỷ lệ đúng, a và b. Đường xanh là xác suất đúng, đường cam là thông tin câu hỏi đã chuẩn hóa.”

*Mô phỏng thay dữ liệu dùng cho phân tích của kỳ thi đang chọn. Nếu EM chạy lâu, chờ xong rồi mới đọc kết quả.*

## 5:15–5:45 · Slide 8 · Kết quả thực nghiệm

*Chuyển về slide 8. Chỉ số liệu trên slide.*

**Lời nói** “Trong lần thực nghiệm đã lưu, hệ thống sinh 24 mã, mỗi mã 12 câu, từ ngân hàng 3.000 câu. Khoảng cách nhỏ nhất là 8 khi yêu cầu tối thiểu 3. Cả 48 phiếu kiểm thử khớp kết quả kỳ vọng. Phần IRT dùng dữ liệu mô phỏng 2.000 thí sinh và 60 câu. Khi đối chiếu với mirt, RMSE của a khoảng 0,0314 và của b khoảng 0,0500.”

*Đây là số liệu thực nghiệm đã lưu trong docs/results.md, không phải số liệu của kỳ thi vừa tạo.*

## 5:45–6:05 · Slide 9 · Giới hạn

*Bấm sang slide 9 – Giới hạn.*

**Lời nói** “Bộ tìm mã có giới hạn số lần thử nên chưa bảo đảm tối ưu. Câu hỏi mẫu cần được giảng viên thẩm định. IRT là ước lượng gần đúng và phụ thuộc dữ liệu. Các kỳ thi được lưu cục bộ trong SQLite, có thể mở lại ở Lịch sử kỳ thi.”

## 6:05–6:20 · Slide 10 · Kết thúc

*Bấm sang slide 10, giữ màn hình đến hết.*

**Lời nói** “Qua demo, em đã tạo mã đề, kiểm tra khoảng cách, xếp ghế và chấm một phiếu có kết quả tính trước. Em xin cảm ơn thầy cô và các bạn đã theo dõi.”

## Ghi chú khi quay

- Dùng bộ `slides_studio.html` đi kèm để số liệu slide 8 khớp bản Studio.
- Sau khi tạo đề, luôn kiểm tra ô Kỳ thi đang chọn trước khi xếp ghế, xuất PDF, chấm hoặc phân tích.
- Nếu thiếu thời gian, lược thao tác tải PDF và phần tính công cụ hoán vị. Giữ ca SV001 và phép tính 7,5.
