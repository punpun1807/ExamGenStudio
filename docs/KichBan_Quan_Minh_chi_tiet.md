# Kịch bản trình bày ExamGen Studio

**Người trình bày** Quân và Minh  
**Thời lượng dự kiến** 5–6 phút, gồm chuyển màn hình và thao tác  
**Tài liệu đi cùng** Bộ 8 slide ExamGen Studio đã tạo

Quân nói phần giải thích và dự đoán kết quả. Minh điều khiển máy, đọc số liệu đang hiện và thực hiện ca kiểm chứng. Chỉ một người dùng chuột để tránh chuyển nhầm màn hình.

## Chuẩn bị trước khi bắt đầu

1. Mở bộ slide ở trang 1. Mở website tại http://127.0.0.1:8765/ trong một cửa sổ khác. Nếu web chưa chạy, mở `run.cmd` trong thư mục `ExamGenStudio` và giữ cửa sổ chạy chương trình.
2. Kiểm tra trang Tổng quan hiện số câu hỏi. Mở thử Tạo đề thi, xác nhận ma trận mặc định có sáu ô, mỗi ô 2 câu. Quay lại Tổng quan.
3. Đặt hai cửa sổ ở vị trí dễ chuyển bằng Alt + Tab. Nếu trình chiếu toàn màn hình, thống nhất trước ai bấm chuyển slide. Minh điều khiển web, Quân báo lúc đổi slide.
4. Khi tạo đề, có thể đặt tên `Demo Quân Minh` để dễ nhận ra kỳ thi. Sau khi sinh, giữ đúng kỳ thi này trong mọi trang có ô Kỳ thi đang chọn.
5. Chuẩn bị giấy ghi `9 ÷ 12 × 10 = 7,5`. Đây là kết quả dự đoán cho ca kiểm chứng ở slide 6.

## 0:00–0:35 · Slide 1–2 · Giới thiệu và luồng sử dụng

**Màn hình** Slide 1. Quân đứng hướng về người nghe. Minh chưa thao tác trên web.

**Quân**  
“Em chào thầy cô và các bạn. Nhóm em trình bày ExamGen Studio, một ứng dụng hỗ trợ tạo nhiều mã đề trắc nghiệm và bố trí chỗ ngồi trong phòng thi. Nhóm sẽ thao tác một kỳ thi mẫu, sau đó kiểm tra một phiếu có điểm tính trước.”

*Quân báo chuyển sang slide 2. Minh chuyển sang cửa sổ web ở trang Tổng quan.*

**Minh**  
“Đây là trang Tổng quan. Các con số lấy từ dữ liệu đang lưu. Ngân hàng mẫu có 3.000 câu. Em sẽ mở Ngân hàng câu hỏi để xem cách phân loại.”

*Minh bấm Ngân hàng câu hỏi ở menu trái, chỉ hai bộ lọc Chủ đề và Mức độ. Không cần sửa câu hỏi.*

**Quân**  
“Ở đây có các nhóm Số học, Tổ hợp và Đồ thị. Từ ngân hàng này, mình chọn số câu cho từng nhóm để tạo đề.”

## 0:35–1:35 · Slide 3 · Tạo đề và sinh mã

*Quân chuyển slide 3. Minh bấm Tạo đề thi trên menu trái. Minh chỉ lần lượt ô tên kỳ thi, Số mã đề và Khoảng cách Hamming tối thiểu.*

**Minh**  
“Em mở Tạo đề thi. Em đặt tên kỳ thi là Demo Quân Minh, giữ 4 mã đề và ngưỡng khoảng cách 3. Bên dưới là ma trận chọn câu.”

*Minh nhập tên nếu muốn, sau đó di chuột qua hàng Số học, Tổ hợp, Đồ thị. Giữ mỗi ô bằng 2.*

**Minh**  
“Mỗi chủ đề lấy hai câu Cơ bản và hai câu Vận dụng. Vậy một chủ đề có bốn câu, cả ba chủ đề có 12 câu. Em bấm Sinh mã đề.”

*Minh bấm Sinh mã đề một lần, đợi trang Kiểm tra mã đề hiện. Nếu có thông báo lỗi, đọc nội dung trước khi thao tác tiếp.*

**Quân**  
“Hệ thống dùng Fisher–Yates để trộn câu và phương án. Mỗi mã lưu thứ tự riêng cùng đáp án tương ứng. Khi chấm, hệ thống sẽ tra đúng mã của từng thí sinh.”

## 1:35–2:05 · Slide 4 · Kiểm tra Hamming

*Quân chuyển slide 4, chỉ hai hàng minh họa. Minh giữ trang ma trận khoảng cách trên web.*

**Quân**  
“Khoảng cách Hamming là số vị trí khác nhau. Ở ví dụ trên slide, hàng A là 1, 2, 3, 4. Hàng B là 2, 1, 4, 3. Cả bốn vị trí đều khác nên khoảng cách bằng 4.”

*Minh chỉ đường chéo của bảng trên web, sau đó chỉ một ô ngoài đường chéo và số Khoảng cách nhỏ nhất.*

**Minh**  
“Trên web, đường chéo bằng 0 vì mỗi mã so với chính nó. Ô này cho biết hai mã khác nhau bao nhiêu vị trí. Giá trị nhỏ nhất đang hiện đạt ngưỡng 3 mà mình đã đặt.”

*Minh đọc số thực tế đang hiện nếu cần. Mỗi lần sinh có thể cho kết quả khác.*

## 2:05–2:50 · Slide 5 · Bố trí phòng thi

*Quân chuyển slide 5. Minh bấm Sơ đồ phòng thi, kiểm tra kỳ thi đang chọn là Demo Quân Minh.*

**Quân**  
“Mỗi ghế được xem như một đỉnh của đồ thị. Hai ghế kề ngang, dọc hoặc chéo được xem là có cạnh nối. DSATUR phân mã sao cho các ghế kề nhận mã khác nhau.”

*Minh chỉ ô Số hàng và Số cột, giữ 4 và 6, để trống ô Ghế trống. Bấm Xếp ghế DSATUR.*

**Minh**  
“Em dùng phòng 4 hàng, 6 cột. Sơ đồ vừa hiện có 24 vị trí. Em chỉ hai ghế cạnh nhau ở đây và hai ghế chéo ở đây. Các ghế kề có mã khác nhau.”

*Minh chỉ trực tiếp hai cặp ghế phù hợp trên sơ đồ. Không đọc tên mã theo slide vì màu và vị trí trên web có thể khác.*

**Minh**  
“Nếu có ghế không sử dụng, mình nhập tọa độ như 1,2 vào ô Ghế trống rồi xếp lại. Nút Tải CSV xuất danh sách hàng, cột và mã đề.”

## 2:50–4:10 · Slide 6 · Ca kiểm chứng chấm bài

*Quân chuyển slide 6. Minh bấm Chấm bài, kiểm tra kỳ thi đang chọn. Minh bấm Tạo phiếu mẫu, chưa bấm Chấm bài.*

**Minh**  
“Để kiểm chứng, em tạo phiếu mẫu. Dòng SV001 có mã 101 và đủ 12 đáp án đúng. Em sẽ cố ý đổi ba đáp án đầu, giữ nguyên chín đáp án còn lại.”

*Minh đặt con trỏ vào ô Nội dung CSV. Chỉ sửa ba ô Q1, Q2, Q3 của dòng SV001. Mỗi chữ phải đổi sang một chữ khác trong A, B, C, D. Ví dụ nếu ba chữ đầu là A,C,D thì sửa thành B,D,A. Giữ nguyên mã SV001, mã đề 101 và các cột còn lại.*

**Quân**  
“Bây giờ ta biết trước kết quả. Ba câu đầu sai và chín câu còn lại đúng. Điểm theo thang 10 là 9 chia 12 rồi nhân 10, bằng 7,5. Ta sẽ đối chiếu với kết quả hệ thống.”

*Minh bấm Chấm bài. Đợi bảng Kết quả chấm hiện, tìm dòng SV001. Chỉ lần lượt cột Câu đúng và Điểm / 10.*

**Minh**  
“Dòng SV001 hiển thị 9 trên 12 và 7,50 điểm. Kết quả khớp với phép tính tay. Các phiếu khác giữ nguyên để hệ thống chấm theo mã tương ứng.”

*Nếu kết quả khác, kiểm tra lại đã đổi đúng ba chữ và đang chọn đúng kỳ thi. Chỉ nói kết quả sau khi đọc bảng thực tế.*

## 4:10–5:00 · Slide 7 · Phân tích IRT

*Quân chuyển slide 7, chỉ công thức và hai tham số. Minh mở Phân tích IRT trên web.*

**Quân**  
“Sau khi chấm, hệ thống có thể phân tích câu hỏi bằng mô hình IRT hai tham số. Theta biểu diễn năng lực. Hệ số a thể hiện độ phân biệt, còn b là độ khó. Theo công thức này, khi theta bằng b thì xác suất đúng là 0,5.”

*Minh giữ Số thí sinh mô phỏng bằng 200, bấm Mô phỏng. Khi có thông báo hoàn tất, bấm Ước lượng EM. Đợi bảng tham số hiện rồi bấm Xem ở một câu.*

**Minh**  
“Em vừa mô phỏng 200 thí sinh và chạy EM để ước lượng a và b. Bảng cho biết tỷ lệ trả lời đúng của từng câu. Khi chọn Xem, đường xanh là xác suất đúng, đường cam là thông tin câu hỏi đã chuẩn hóa.”

*Minh chỉ đường cong đang hiện. Nếu EM còn chạy, chờ thông báo hoàn tất rồi mới chuyển sang slide cuối.*

## 5:00–5:35 · Slide 8 · Kết thúc

*Quân chuyển slide 8. Minh dừng thao tác web để người nghe nhìn slide.*

**Quân**  
“Trong thực nghiệm đã lưu, nhóm sinh 24 mã đề với khoảng cách nhỏ nhất bằng 8 khi yêu cầu tối thiểu là 3. Bộ kiểm thử cũng đối chiếu 48 phiếu có số câu đúng biết trước và các kết quả đều khớp.”

**Minh**  
“Với dữ liệu mô phỏng 2.000 thí sinh và 60 câu, nhóm đã đối chiếu IRT với mirt. Sai số RMSE giữa hai cách ước lượng của a khoảng 0,0314, của b khoảng 0,0500. Nhóm em xin cảm ơn thầy cô và các bạn đã theo dõi.”

## Ghi nhớ khi tập

- Quân nói xong câu chuyển ý rồi mới ra hiệu Minh bấm. Minh đợi màn hình cập nhật trước khi chỉ số liệu.
- Slide 4 dùng hoán vị bốn vị trí để minh họa. Đề thực tế mặc định có 12 câu.
- Ca 9/12 chỉ đúng khi đổi đúng ba đáp án của SV001. Không đổi mã đề hoặc số cột CSV.
- Mô phỏng 200 thí sinh thay thế dữ liệu phân tích của kỳ thi đang chọn. Bảng điểm đã chấm vẫn được giữ.
- Nếu thiếu thời gian, lược phần giải thích IRT trên web và dùng slide 7 để nói ngắn. Giữ phần kiểm chứng ở slide 6.
- Số liệu trên slide 8 lấy từ `docs/results.md` và bộ kết quả trong `docs/experiment-data/`.
