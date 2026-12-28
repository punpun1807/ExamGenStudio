# Cơ sở toán học

## T1 · Số mất thứ tự

Gọi Dq là số hoán vị của q phần tử không có điểm cố định. Theo nguyên lý bù trừ, với Ai là tập hoán vị cố định vị trí i, ta có

```text
Dq = q! × sum(i=0..q) (-1)^i / i!
D0 = 1, D1 = 0.
```

Mỗi giao của i tập có (q−i)! phần tử, và có tổ hợp C(q,i) cách chọn giao. Từ khai triển của e⁻¹, Dq/q! tiến tới e⁻¹.

Để lập truy hồi, chọn ảnh j của phần tử đầu tiên, có q−1 cách. Nếu j cũng ánh xạ về phần tử đầu thì còn D(q−2) cách. Nếu hai phần tử không tạo chu trình độ dài hai, bỏ phần tử đầu khỏi chu trình chứa nó thì còn một mất thứ tự trên q−1 phần tử. Chèn lại trước j khôi phục duy nhất hoán vị ban đầu. Vì vậy Dq = (q−1)(D(q−1) + D(q−2)).

## T2 · Sinh đều

Fisher–Yates ở bước i chọn đều một trong i+1 phần tử chưa cố định, đặt nó vào vị trí i. Mỗi hoán vị tương ứng duy nhất với một dãy lựa chọn, có xác suất tích 1/q! theo giả thiết các lần chọn độc lập và đều.

Lấy mẫu loại bỏ giữ một hoán vị khi không có điểm cố định. Điều kiện hóa phân phối đều trên tập được giữ cho xác suất 1/Dq của mỗi kết quả. Số lần thử kỳ vọng là q!/Dq, tiến tới e.

Bộ sinh trực tiếp chọn j đều trong q−1 khả năng. Hai nhánh có xác suất lần lượt D(q−2)/(D(q−1)+D(q−2)) và D(q−1)/(D(q−1)+D(q−2)). Theo quy nạp, mỗi kết quả trong nhánh có xác suất nghịch đảo số phần tử nhánh. Nhân các xác suất cho kết quả 1/Dq. Mã dùng số nguyên để chọn nhánh.

Kiểm định chi bình phương so sánh tần số quan sát với kỳ vọng đều. Giá trị p lớn không chứng minh tính đều. Trường hợp chỉ có một kết quả có thể xảy ra không có kiểm định chi bình phương hữu ích.

## T3 · Hình vuông Latin

Đặt L(r,c) = (r+c) mod k với chỉ số từ 0 đến k−1. Mỗi hàng và mỗi cột là một hoán vị vì phép cộng một hằng số theo modulo là song ánh. Hai hàng khác nhau có giá trị khác nhau ở mọi cột. Do đó k hàng tạo k mã có khoảng cách Hamming bằng k.

## T4 · Mã hoán vị

Trong S_q, hoán vị cách một hoán vị cho trước đúng i vị trí được tạo bằng cách chọn i vị trí và mất thứ tự chúng. Quả cầu bán kính r có thể tích V(q,r) = sum(i=0..r) C(q,i)Di.

Với khoảng cách tối thiểu d, một mã cực đại theo quan hệ bao hàm phải phủ S_q bằng các quả cầu bán kính d−1. Nếu còn một hoán vị chưa được phủ thì có thể thêm nó vào mã. Suy ra |C| ≥ ceil(q!/V(q,d−1)). Đây là cận cho mã cực đại theo bao hàm và cũng là cận dưới cho kích thước mã lớn nhất.

Xóa d−1 vị trí cố định khỏi mỗi từ mã. Hai từ khác nhau vẫn phải khác nhau trên các vị trí còn lại. Số dãy gồm q−d+1 phần tử phân biệt từ q phần tử là q!/(d−1)!, nên |C| không vượt cận này.

Ứng dụng thử các hoán vị Fisher–Yates và chỉ nhận mã đạt d với mọi mã đã nhận. Ngân sách thử hữu hạn có thể dừng trước khi mã cực đại. Bảng thực nghiệm so kích thước tìm được với hai cận và ghi giới hạn tìm kiếm.

## T5 · Tô màu phòng thi

Mỗi ghế sử dụng là một đỉnh. Hai đỉnh nối cạnh khi khoảng cách Chebyshev của chúng bằng 1. DSATUR chọn đỉnh chưa tô có số màu khác nhau ở lân cận lớn nhất, phá hòa bằng bậc rồi tọa độ, và gán một màu chưa dùng ở lân cận.

Khối 2 × 2 là clique 4 đỉnh nên cần ít nhất 4 màu. Với khoảng cách Chebyshev không quá r, khối (r+1) × (r+1) là clique. Tô theo cặp (hàng mod (r+1), cột mod (r+1)) cho đúng (r+1)² màu trên lưới đầy đủ đủ lớn. Hai ghế kề nhau không thể có cùng cặp phần dư. Bỏ ghế trống không tạo thêm cạnh, nên cách tô vẫn hợp lệ trên đồ thị con. DSATUR của ứng dụng dùng r=1 và có thể báo thất bại nếu số mã không đủ cho cách tô tham lam.

## T6 · IRT 2PL và EM

Với tham số câu cố định a_i > 0 và b_i hữu hạn, P_i(θ) = 1/(1+exp(−a_i(θ−b_i))). Log hợp lý cho một thí sinh là tổng x_i log P_i + (1−x_i) log(1−P_i). Đạo hàm bậc nhất bằng sum a_i(x_i−P_i), đạo hàm bậc hai bằng −sum a_i² P_i(1−P_i), luôn âm khi θ hữu hạn và có ít nhất một câu.

Nếu có cả câu đúng và câu sai, đạo hàm đổi dấu từ dương sang âm khi θ đi từ −∞ đến +∞. Có đúng một nghiệm hữu hạn. Nếu tất cả đúng hoặc tất cả sai, cực đại không đạt tại một θ hữu hạn. Newton có tìm kiếm theo tia có thể giảm bước khi log hợp lý không tăng.

Để ước lượng tham số câu, cố định phân phối năng lực N(0,1) nhằm xác định thang đo. Bước E tính xác suất hậu nghiệm tại các nút cầu phương bằng tích xác suất đáp ứng và trọng số tiên nghiệm, sau đó chuẩn hóa theo từng thí sinh. Bước M tối đa hóa tổng log hợp lý có trọng số hậu nghiệm cho từng câu. Ứng dụng dùng 21 nút Gauss–Hermite và cập nhật Newton có tìm kiếm theo tia cho a và c = −ab, với 0,15 ≤ a ≤ 4. Giá trị b được suy ra từ −c/a.

Đường thông tin của câu là I_i(θ) = a_i² P_i(θ)(1−P_i(θ)). Biểu đồ chia cho a_i²/4 để hiển thị trên cùng trục với xác suất. EM có thể dừng ở giới hạn vòng lặp và dữ liệu toàn đúng hoặc toàn sai có thể cho ước lượng kém ổn định. Việc đối chiếu với mirt cần dùng cùng ma trận đáp ứng và cùng quy ước thang đo.
