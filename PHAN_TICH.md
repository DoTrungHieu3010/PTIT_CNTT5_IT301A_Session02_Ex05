# Phản biện mã do AI viết: báo cáo khách hàng thân thiết

## 1. Các bộ dữ liệu thử

| Bộ | Dữ liệu (buyers, min_orders) | Kết quả đúng | Kết quả của mã AI | Đúng / Sai | Sau khi sửa (hàm 1 / hàm 2) |
|---|---|---|---|---|---|
| 1 | (["KH01", "KH01"], 2) | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 2 | (["kh01 ", "KH01"], 2) | ["KH01"] | [] | Sai | ["KH01"] / ["KH01"] |
| 3 | (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2) | ["KH02", "KH09"] | ["KH09", "KH02"] | Sai | ["KH02", "KH09"] / ["KH02", "KH09"] |
| 4 | (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2) | ["KH01", "KH03"] | [] | Sai | ["KH01", "KH03"] / ["KH01", "KH03"] |
| 5 | (["KH01", "KH02", "KH01", "KH03", "KH01"], 2) | ["KH01"] | ["KH01"] | Đúng | ["KH01"] / ["KH01"] |
| 6 | (["KH01", "KH02"], 1) | ["KH01", "KH02"] | [] | Sai | ["KH01", "KH02"] / ["KH01", "KH02"] |

## 2. Các lỗi tìm được
| Lỗi | Bộ dữ liệu làm lộ lỗi | Dòng lệnh gây lỗi | Nguyên nhân |
|---|---|---|---|
| 1 | Bộ 1: (["KH01", "KH01"], 2) | if buyers.count(b) > min_orders and b not in result: | dùng dấu > nên khách có đúng min_orders đơn bị bỏ sót |
| 2 | Bộ 2: (["kh01 ", "KH01"], 2) | for b in buyers, buyers.count(b) | không chuẩn hóa strip và upper nên cùng một khách bị coi là hai mã khác nhau |
| 3 | Bộ 3: (["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], 2) | return result | thêm theo thứ tự gặp trong buyers mà không sắp xếp tăng dần |

### Chạy tay lỗi 1
buyers = ["KH01", "KH01"], min_orders = 2:

| Lượt | b | buyers.count(b) | count > 2 | result |
|---|---|---|---|---|
| 1 | "KH01" | 2 | Sai | [] |
| 2 | "KH01" | 2 | Sai | [] |

### Chạy tay lỗi 2
buyers = ["kh01 ", "KH01"], min_orders = 2:

| Lượt | b | buyers.count(b) | Ghi chú | result |
|---|---|---|---|---|
| 1 | "kh01 " | 1 | Không khớp với "KH01" | [] |
| 2 | "KH01" | 1 | Không khớp với "kh01 " | [] |

### Chạy tay lỗi 3
buyers = ["KH09", "KH09", "KH09", "KH02", "KH02", "KH02"], min_orders = 2:

| Lượt | b | buyers.count(b) | result |
|---|---|---|---|
| 1 | "KH09" | 3 | ["KH09"] |
| 2-3 | "KH09" | 3 | ["KH09"] (đã có) |
| 4 | "KH02" | 3 | ["KH09", "KH02"] |
| 5-6 | "KH02" | 3 | ["KH09", "KH02"] (không xếp lại) |

## 3. Độ phức tạp thật của mã AI
Số lần so sánh của count() với n đơn của n khách khác nhau: mỗi lượt count() duyệt hết n phần tử, lặp n lượt nên tổng là n * n = n^2 lần

Số lần so sánh của in result: 
nếu min_orders <= 1 thì lượt thứ k so với k - 1 phần tử trong result, tổng n(n - 1)/2 lần

Big-O thời gian: O(n^2)
bộ nhớ phụ: O(n)
Thời gian đo với 50.000 đơn: 88.95

## 4. Nhật ký giữ – sửa – loại bỏ
| Phần trong mã của AI | Quyết định (giữ / sửa / loại bỏ) | Lý do |
|---|---|---|
| Vòng lặp for b in buyers | sửa | Phải duyệt trên list đã chuẩn hóa strip().upper() |
| buyers.count(b) > min_orders | sửa | Đổi thành >= min_orders và đếm trên list đã chuẩn hóa |
| b not in result và append | giữ | Vẫn tránh trùng mã trong hàm dùng count() |
| Giá trị trả về result | sửa | Cần gọi result.sort() trước khi trả về |
| Lời giải thích "O(n), bộ nhớ phụ O(1)" | loại bỏ | Sai, thực tế thời gian là O(n^2) và bộ nhớ phụ là O(n) |

## 5. Giải pháp thứ hai
tạo list mới đã chuẩn hóa mã khách rồi sắp xếp tăng dần để các mã giống nhau đứng cạnh nhau duyệt một lần để đếm số đơn của từng nhóm và thêm vào kết quả 

Mã giả:
nếu buyers rỗng: trả về []
cleaned = sorted(b.strip().upper() cho từng b trong buyers)
result = []
current = cleaned[0], count = 1
duyệt i từ 1 đến len(cleaned) - 1:
    nếu cleaned[i] == current: count += 1
    ngược lại:
        nếu count >= min_orders: thêm current vào result
        current = cleaned[i], count = 1
nếu count >= min_orders: thêm current vào result
trả về result

| Tiêu chí | Mã AI đã sửa | Giải pháp thứ hai |
|---|---|---|
| Thời gian (Big-O) | O(n^2) | O(n log n) |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Thời gian đo với 50.000 đơn | 88.95 | 0.04 |
| Dễ đọc | Rất ngắn | Dài hơn nhưng vẫn dễ hiểu |
| Phù hợp với 100 đơn haowcj 50.000 đơn | Ổn với 100 đơn nhưng chậm với 50.000 đơn | Tốt cho cả 100 đơn và 50.000 đơn |

Giải pháp chọn cho báo cáo quý và lý do: Chọn giải pháp thứ hai vì kết quả đúng nhưng chạy 50.000 đơn chỉ mất 0.04 giây
