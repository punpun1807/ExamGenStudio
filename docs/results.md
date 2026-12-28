# Kết quả thực nghiệm

Kết quả dưới đây được tính trên dữ liệu mô phỏng có hạt giống cố định. Xem số liệu đầy đủ trong [experiment-data/results.json](experiment-data/results.json).

## Sinh đề và chấm bài

Ngân hàng có 3.000 câu. Bộ sinh tạo 24 mã, mỗi mã 12 câu, với khoảng cách nhỏ nhất 8 khi yêu cầu tối thiểu 3. Thời gian sinh trong lần đo là khoảng 0,0026 giây, chưa tính thời gian tạo ngân hàng và ghi SQLite.

Kiểm thử luồng nghiệp vụ tạo 48 phiếu có số câu sai biết trước trên 24 mã. Cả 48 kết quả khớp số câu đúng dự kiến. Bộ kiểm thử cũng kiểm tra ghế kề và xuất PDF.

## Kiểm định đồng đều

Mỗi bậc từ 2 đến 8 dùng 500.000 mẫu cho mỗi phương pháp. Kết quả chi tiết và số bậc tự do có trong tệp JSON. Trường hợp chỉ có một mất thứ tự có p để trống.

Lần đo đầu, bộ sinh trực tiếp tại q=8 có p xấp xỉ 0,00187. Kiểm tra độc lập với hạt giống 314159 và 500.000 mẫu cho p xấp xỉ 0,82824. Kết quả đầu cần được giữ trong báo cáo vì kiểm định ngẫu nhiên có thể cho giá trị p nhỏ. Với nhiều phép kiểm định, xác suất xuất hiện ít nhất một giá trị nhỏ tăng lên.

Chạy lại kiểm tra bổ sung bằng `python experiments.py --confirm-direct`.

## Mã hoán vị

Kịch bản thử q bằng 4, 6, 8, 10, 12 và d bằng 2, 3, 4. Mỗi lần tìm giới hạn 5.000 ứng viên và 100 mã. Kết quả JSON ghi kích thước tìm được cùng cận quả cầu và cận chọc thủng. Giới hạn tìm kiếm có thể khiến kích thước nhỏ hơn cận dưới cho mã cực đại.

## IRT

Với 60 câu mô phỏng và 2.000 thí sinh, sai số trung bình bình phương của a và b lần lượt là 0,00766 và 0,00706. Với 500 thí sinh, hai giá trị tương ứng là 0,01451 và 0,02536. Mẫu 500 đạt giới hạn 60 vòng, mẫu 2.000 hội tụ sau 49 vòng.

Đối chiếu cùng ma trận đáp ứng với mirt 1.49 cho RMSE của a bằng 0,03140 và của b bằng 0,05003. Kết quả từng câu nằm trong [mirt-comparison.csv](experiment-data/mirt-comparison.csv). R 4.6.1 phát cảnh báo gói mirt được biên dịch với R 4.6.2 và phép tính đã hoàn tất.

## Chạy lại

```text
python -m pytest -q
python experiments.py --full
Rscript docs/compare_mirt.R
```

Để cài mirt trên Windows nếu chưa có, có thể chạy `Rscript docs/install_mirt_windows.R` từ thư mục dự án. Thời gian đo và kết quả tối ưu số có thể thay đổi theo máy và phiên bản thư viện.
