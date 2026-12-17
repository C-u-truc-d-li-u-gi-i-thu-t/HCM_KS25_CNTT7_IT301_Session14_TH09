# Phân tích và thiết kế: báo cáo giao dịch VPBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Xem số giao dịch | Không | `Đang có <n> giao dịch.` | Không có |
| 2. Thêm giao dịch | Mã KH (2–6 chữ số), tiền nguyên dương | Chuẩn hóa mã thành chữ hoa, thêm giao dịch | `Lỗi: Mã khách phải là KH và 2 đến 6 chữ số`; `Lỗi: Số tiền phải là số nguyên dương` |
| 3. Báo cáo | Ngưỡng k nguyên từ 1 | Mỗi khách đạt ngưỡng, theo lần xuất hiện đầu; số tiền có dấu chấm phân nhóm | Ngưỡng sai: `Lỗi: Ngưỡng phải là số nguyên từ 1 trở lên`; không có kết quả: `Không có khách nào đạt ngưỡng.` |
| 4. Đo | Không; n cố định 2.000, 4.000, 8.000 | Bảng thời gian bản cũ và bản mới | Không có |
| 5. Thoát | Không | `Đã xuất báo cáo. Tạm biệt!` | Lựa chọn ngoài 1–5 in thông báo lựa chọn không hợp lệ |

Giao dịch có tiền bằng 0 hoặc âm không được tính. Mã khách được bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. Mã vẫn được ghi nhận thứ tự xuất hiện nếu giao dịch đầu tiên của mã đó không hợp lệ.

## 2. Luồng chương trình

1. Khởi tạo danh sách bằng `make_transactions()`.
2. In menu, đọc lựa chọn; xử lý chức năng tương ứng rồi quay lại menu.
3. Khi thêm giao dịch, kiểm tra mã trước, sau đó kiểm tra số tiền; chỉ thêm khi cả hai hợp lệ.
4. Khi báo cáo, đọc ngưỡng bằng `parse_k`; `report_fast` duyệt giao dịch một lần để ghi thứ tự khách, số giao dịch hợp lệ và tổng tiền; sau đó tạo kết quả theo thứ tự khách.
5. Khi đo, chạy bản cũ và mới cho từng kích thước. Lựa chọn 5 kết thúc chương trình.

## 3. Số đo trên máy thực hiện

Đo một lần mỗi cỡ dữ liệu bằng `timeit`; thời gian có thể thay đổi theo máy và tải hệ thống.

| n | bản cũ (ms) | bản mới (ms) |
|---:|---:|---:|
| 2.000 | 62.49 | 0.50 |
| 4.000 | 254.68 | 1.17 |
| 8.000 | 998.84 | 1.93 |

## 4. Phân tích `report_slow`

Gọi n là số giao dịch và m là số mã khách khác nhau. Lượt đầu kiểm tra `code not in customers` với list. Mỗi kiểm tra có thể so sánh đến m mã, tổng cộng tối đa xấp xỉ n·m phép so sánh. Lượt sau lặp m khách, rồi quét n giao dịch cho từng khách, xấp xỉ m·n phép so sánh nữa. Tổng thời gian là O(nm), trường hợp m gần n thành O(n²); bộ nhớ là O(m). `code not in customers` tốn kém vì list phải dò tuần tự từ đầu đến khi tìm thấy mã hoặc hết list.

## 5. Thiết kế `report_fast`

`counts` và `totals` là hai dict tra theo mã đã chuẩn hóa; `order` giữ thứ tự khách lần đầu xuất hiện. Mỗi giao dịch cập nhật tối đa một phần tử. Sau lượt duyệt, lọc `order` theo ngưỡng để tạo kết quả. Thời gian trung bình O(n + m), bộ nhớ O(m). Dict lưu cả khách có 0 giao dịch hợp lệ để không làm mất vị trí của khách xuất hiện đầu bằng giao dịch lỗi.

Với dữ liệu mẫu, sau khi gặp `KH03` ở giao dịch tiền 0, cấu trúc ghi `counts['KH03'] = 0`, `totals['KH03'] = 0` và thêm `KH03` vào `order`. Giao dịch hợp lệ tiếp theo nâng số đếm lên 1; khi ngưỡng đạt, mã vẫn được đưa ra ở vị trí ban đầu.

## 6. Nghiên cứu mở rộng: `defaultdict` và `Counter`

`defaultdict(factory)` gọi factory để tạo giá trị mặc định khi truy cập khóa chưa có; ví dụ `defaultdict(int)` trả 0 cho khóa mới, phù hợp cộng dồn số lượng mà không cần khởi tạo thủ công. `Counter` là kiểu đếm phần tử; `most_common(3)` trả ba phần tử có số đếm cao nhất, các trường hợp đồng hạng giữ thứ tự gặp đầu tiên. Hai kiểu này hữu ích khi tổng hợp dữ liệu; bản triển khai chính vẫn dùng dict thường để thể hiện rõ thao tác `setdefault`/khởi tạo và khớp yêu cầu bài.

Tệp `nghien_cuu.py` so sánh báo cáo dùng dict, `defaultdict` và `Counter` trên cùng 400.000 giao dịch (100 mã để bản cũ chạy được trong thời gian thực tế), kiểm tra kết quả tương đương, đo thời gian và in ba khách có nhiều giao dịch hợp lệ nhất. Bản cũ là O(nm), nên phép đo với 100.000 khách của workload chính sẽ quá lâu; nghiên cứu giảm số mã xuống 100 nhưng vẫn giữ đủ 400.000 giao dịch.

Kết quả chạy trên máy hiện tại (thời gian trung bình ba lần với ba cách mới; bản cũ chạy một lần): dict 77.46 ms, `defaultdict` 80.80 ms, `Counter` 103.24 ms, bản cũ 2,575.15 ms. Ba khách đứng đầu đều có 3.765 giao dịch hợp lệ; thứ tự khi đồng hạng theo lần gặp đầu là `KH0001`, `KH0003`, `KH0005`.

Nguồn tham khảo: [Python documentation: `collections.defaultdict`](https://docs.python.org/3/library/collections.html#collections.defaultdict) mô tả factory cho giá trị mặc định; [Python documentation: `collections.Counter`](https://docs.python.org/3/library/collections.html#collections.Counter) mô tả lớp đếm và `most_common()`.
