# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 |  chuỗi(str)| In ra "Đã thêm phiên (số_phiên)." | Bẫy 5: "Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000" |
| 2 | chuỗi số(int) | In ra: "Trung bình (k) phiên: (giá)" | - k không phải số nguyên dương hoặc <= 0: "Lỗi: Số phiên phải là số nguyên dương" <br> - Danh sách rỗng: "Chưa có dữ liệu giá" |
| 3 | Danh sách giá prices(list[int]) | In ra: "Mua phiên (a), bán phiên (b): lãi (tiền) mỗi cổ phiếu." | Giá giảm dần, rỗng hoặc 1 phiên: "Không có cách mua bán nào có lãi." |
| 4 | Không có | Bảng n, best_trade (ms), getsizeof| Không có |
| 5 | Không có | In ra:" Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!" | In ra: "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."|
## 2. Luồng chương trình
```
tạo list giá mẫu
lặp mãi:
  in menu, đọc lựa chọn
  thử:
    1 -> đọc giá, add_price, in "Đã thêm phiên (số phiên)."
    2 -> đọc k, kiểm tra k là số nguyên dương, recent_average, in danh sách và trung bình
    3 -> best_trade, in kết quả hoặc "Không có cách mua bán nào có lãi."
    4 -> benchmark, in bảng
    5 -> in lời chào, thoát vòng lặp
    khác -> báo lỗi menu
  nếu gặp ValueError: in "Lỗi: (thông báo)" rồi quay lại đầu vòng lặp (chương trình không dừng)
  nếu hết dữ liệu nhập: thoát êm
```
## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | n(n-1) / 2 | O(n^2) | khoảng 44 ns mỗi cặp |
| Một lượt | n−1 (1 lượt lặp) | O(n)| khoảng 34 ms |

Chạy tay trên 10 phiên mẫu:

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| 1	| 97.500 | Phiên 1 (97.500)	| Không có (0)
| 2	| 98.200 | Phiên 1 (97.500)	| 700 (mua 1, bán 2)
| 3	| 96.800 | Phiên 3 (96.800)	| 700 (mua 1, bán 2)
| 4	| 95.400 | Phiên 4 (95.400)	| 700 (mua 1, bán 2)
| 5	| 99.100 | Phiên 4 (95.400) | 3.700 (mua 4, bán 5)
| 6	| 101.300 | Phiên 4 (95.400) | 5.900 (mua 4, bán 6)
| 7	| 100.200 | Phiên 4 (95.400) | 5.900 (mua 4, bán 6)
| 8	| 102.800 | Phiên 4 (95.400) | 7.400 (mua 4, bán 8)
| 9	| 101.900 | Phiên 4 (95.400) | 7.400 (mua 4, bán 8)
| 10 | 103.500 | Phiên 4 (95.400) | 8.100 (mua 4, bán 10)


## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.13.13

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | 3.40 | 444376 |
| 100.000 | 7.10 (x2.1) | 800984 |
| 200.000 | 13.61 (x1.9) | 1624056 |