# Phân tích và thiết kế: kế hoạch tiết kiệm góp tăng dần

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `savings_schedule` | balance, goal, monthly, step: `int` | Danh sách các bộ (tháng, số dư cuối tháng) từ tháng 1 đến tháng đạt mục tiêu | `[]` nếu số dư ban đầu đã đạt mục tiêu; `None` nếu dữ liệu không hợp lệ hoặc không đạt mục tiêu sau 600 tháng |
| `months_needed` | balance, goal, monthly, step: `int` | Số tháng cần thiết | `0` nếu đã đủ mục tiêu; `None` nếu dữ liệu không hợp lệ hoặc không đạt mục tiêu sau 600 tháng |
| `plan_message` | balance, goal, monthly, step: `int` | Chuỗi thông báo số tháng, mức góp tháng cuối và số dư cuối | `"Đã đủ mục tiêu."`, `"Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."` hoặc `"Dữ liệu không hợp lệ."` |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

1. Khi nào hàm dừng?
2. Kết quả của bài toán nhỏ được kết hợp như thế nào để tạo kết quả bài toán lớn?
3. Tiến về cơ sở: Mỗi lần gọi tiếp theo, tham số nào thay đổi để tiến gần trường hợp cơ sở?

| Hàm | Cơ sở | Phần ghép | Tiến về cơ sở | Độ sâu lớn nhất |
|---|---|---|---|---|
| `savings_schedule` | Không áp dụng | Không áp dụng | Không áp dụng; dùng biến `month` tăng từ 1 đến 600 | Không tăng theo số tháng; không có call stack đệ quy |
| `months_needed` | Không áp dụng | Không áp dụng | Không áp dụng; gọi `savings_schedule` để lấy lịch | Không tăng theo số tháng; chỉ có lời gọi hàm thông thường |
| `plan_message` | Không áp dụng | Không áp dụng | Không áp dụng; gọi `savings_schedule` để lấy lịch | Không tăng theo số tháng; chỉ có lời gọi hàm thông thường |

## 3. Đệ quy hay vòng lặp cho savings_schedule; giới hạn 600 tháng

- Dùng vòng lặp. Vòng lặp không tạo thêm một lời gọi hàm cho mỗi tháng, dễ kiểm soát giới hạn 600 tháng và thuận tiện nếu sau này tăng số tháng lên 5.000. Không cần tăng giới hạn đệ quy chỉ để xử lý một bài toán có thể giải quyết bằng vòng lặp.

## 4. Chạy tay bẫy 2

| Tháng | Mức góp | Có góp? | Số dư |
|---|---|---|---|
| 1 | -200.000đ | Không | 0đ |
| 2 | -100.000đ | Không | 0đ |
| 3 | 0đ | Không | 0đ |
| 4 | 100.000đ | Có | 100.000đ |

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `savings_schedule` | O(n) | O(n) |
| `months_needed` | O(n) | O(n) |
| `plan_message` | O(n) | O(n) |

## Nghiên cứu mở rộng

1. Giới hạn độ sâu đệ quy, rủi ro khi nâng giới hạn
Python cung cấp hai hàm:
- sys.getrecursionlimit(): lấy giới hạn độ sâu đệ quy hiện tại.
- sys.setrecursionlimit(limit): thay đổi giới hạn độ sâu đệ quy.
Giới hạn này giúp ngăn chương trình gọi đệ quy quá sâu, làm tràn ngăn xếp C (C stack) và khiến trình thông dịch Python bị lỗi hoặc bị sập. 

2. Nếu đặt giới hạn quá cao, chương trình có thể sử dụng quá nhiều stack và gây crash thay vì chỉ nhận được RecursionError. Giới hạn tối đa an toàn còn phụ thuộc vào nền tảng đang chạy Python. Vì vậy, không nên tùy tiện tăng giới hạn để thay thế việc thiết kế thuật toán phù hợp.

Giới hạn độ sâu đệ quy, rủi ro khi nâng giới hạn:

| Giới hạn | Độ sâu chạy được |
|---|---|
| mặc định | 996 |
| 5.000 | 4996 |

Phiên bản Python: 3.12.10

Đề xuất khi nâng lên 5.000 tháng: Nếu sau này nhóm nâng giới hạn kế hoạch từ 600 lên 5.000 tháng, em đề xuất tiếp tục sử dụng vòng lặp trong savings_schedule.

Nguồn đã đọc:

1. Python Software Foundation – sys — System-specific parameters and functions: tài liệu về sys.getrecursionlimit() và sys.setrecursionlimit().
2. Python Software Foundation – Exception Handling — Python C API: giải thích cơ chế bảo vệ stack khỏi tràn do đệ quy.