### Phân tích và thiết kế: định dạng số tiền trên biên lai
#### 1. Input / Output
| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| ------ | ------ | ------ | ------ |
| format_money | amount: số nguyên (int) | Chuỗi (str) biểu diễn số tiền có dấu chấm ngăn cách hàng nghìn (ví dụ 1234567 -> "1.234.567") | Bẫy số dưới 1.000 (0, 7, 950): trả về nguyên chuỗi chữ số không có dấu chấm. Bẫy nhóm 3 chữ số có số 0 ở đầu (1005 -> "1.005", 1000005 -> "1.000.005"): đệm đủ 3 chữ số ở phần đuôi. Bẫy số âm (-1500000 -> "-1.500.000", -999 -> "-999"): có dấu "-" ở đầu. |
| receipt_line | name: chuỗi (str), amount: số nguyên (int) | Chuỗi (str) dạng "Chuyển tiền cho <tên đã bỏ khoảng trắng hai đầu>: <số tiền định dạng>đ" | Bẫy tên người nhận chỉ có khoảng trắng hoặc rỗng ("   ", ""): thay tên bằng "Không rõ người nhận". |

#### 2. Ba câu hỏi kiểm tra cho format_money
- Trường hợp cơ sở: Khi amount < 1000 (sau khi đã tách riêng dấu âm), trả về trực tiếp str(amount) mà không cần gọi đệ quy nữa.
- Phần ghép từ kết quả nhỏ hơn: Lấy kết quả định dạng của phần đầu format_money(amount // 1000), nối thêm dấu "." và 3 chữ số cuối lấy từ phần dư amount % 1000 được đệm đủ 3 chữ số (bằng cách thêm các số 0 ở đầu nếu phần dư nhỏ hơn 100).
- Tiến về cơ sở: Mỗi lần gọi đệ quy truyền vào amount // 1000 nên giá trị tham số giảm đi 1.000 lần (mất đi 3 chữ số ở cuối), chắc chắn giảm dần về mức nhỏ hơn 1.000.

#### 3. Chạy tay format_money(1005000)
| Lời gọi | amount | Phần đầu | Ba chữ số cuối | Trả về |
| ------ | ------ | ------ | ------ | ------ |
| 1 | 1005000 | 1005 | "000" | "1.005.000" |
| 2 | 1005 | 1 | "005" | "1.005" |
| 3 | 1 | Không chia tiếp (cơ sở) | Không tách | "1" |

Bước làm cách viết nhanh ra 1.5.0: Ở bước ghép chuỗi, nếu chỉ nối trực tiếp str(amount % 1000) mà không đệm đủ 3 chữ số cho phần dư, thì phần dư 5 của 1005 sẽ biến thành "5" thay vì "005" và phần dư 0 của 1005000 biến thành "0" thay vì "000", tạo ra chuỗi sai là "1.5.0".

#### 4. Xử lý số âm ở đâu
- Số âm nên được xử lý ở trước khi đệ quy (ngay đầu hàm format_money).
- Lý do: Nếu kiểm tra amount < 0 một lần duy nhất ở đầu hàm rồi trả về "-" + format_money(-amount), thì các lời gọi đệ quy bên trong chỉ làm việc với số nguyên không âm. Nếu để vào phần ghép hay cơ sở sẽ khiến dấu "-" bị lặp lại ở nhiều nhóm hoặc làm sai phép chia lấy dư trong Python (ví dụ -1005 // 1000 cho ra -2 thay vì -1).

#### 5. Số lời gọi với số có d chữ số
- Số lời gọi đệ quy: Mỗi lời gọi xử lý 3 chữ số nên một số có d chữ số cần tổng cộng ceil(d / 3) (hay (d + 2) // 3) lời gọi hàm.
- Không cần lo RecursionError: Giới hạn đệ quy mặc định của Python là 1.000 tầng, tương ứng với số tiền có tới 3.000 chữ số (lớn hơn rất nhiều so với mọi giá trị tiền tệ thực tế).
- Về phương án đổi sang str(amount) rồi chèn dấu chấm từ phải sang: Cách này có thể làm bằng vòng lặp hoặc cắt chuỗi mà không cần đệ quy.
  - Ưu điểm: Thao tác trực tiếp trên chuỗi sẵn có nên dễ hình dung và không tốn bộ nhớ ngăn xếp gọi hàm.
  - Nhược điểm: Phải tạo nhiều chuỗi trung gian hoặc đảo ngược chuỗi để đếm bước nhảy 3 ký tự, không tận dụng trực tiếp cấu trúc toán học chia 1.000 của hệ thập phân.

- Bảng bộ dữ liệu thử:

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
| ------ | ------ | ------ |
| format_money(1234567) | "1.234.567" | "1.234.567" |
| format_money(0) | "0" | "0" |
| format_money(950) | "950" | "950" |
| format_money(1005) | "1.005" | "1.005" |
| format_money(1000005) | "1.000.005" | "1.000.005" |
| format_money(-1500000) | "-1.500.000" | "-1.500.000" |
| receipt_line("   ", 20000) | "Chuyển tiền cho Không rõ người nhận: 20.000đ" | "Chuyển tiền cho Không rõ người nhận: 20.000đ" |

#### 6. Độ phức tạp
- Theo số chữ số d: O(d) (chính xác là khoảng d / 3 lời gọi đệ quy, mỗi lần nối chuỗi tốn thời gian tuyến tính theo độ dài chuỗi).
- Theo giá trị n của số tiền: O(log n) (do số chữ số d tỉ lệ với log cơ số 10 của n, mỗi bước chia n cho 1.000).
- Lý do hai cách ghi đều đúng: Vì số chữ số d chính là log cơ số 10 của giá trị n (d xấp xỉ log10(n) + 1), nên O(d) và O(log n) thực chất biểu diễn cùng một tốc độ tăng trưởng của thuật toán.