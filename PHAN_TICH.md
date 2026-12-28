# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Input | Output hợp lệ | Bẫy & thông báo |
| --- | --- | --- | --- |
| 1. Xem | Menu phụ `1`/`2` | In bản sao đã xếp + `(xếp xong sau <k> lượt)`; `0` ghế in `Hết vé`; cùng khóa theo mã (`S1` trước `S5`); không sửa lịch gốc | Nhập khác `1`, `2` → `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` (đã xếp: 1 lượt, lệch 1 cặp: 2 lượt, rỗng: 0 lượt) |
| 2. Thêm | Mã, phim, giờ `HH:MM`, ghế `0..200` | `Đã thêm suất <MÃ>` | Mã trống/trùng → `Lỗi: Mã suất trống hoặc đã có: <mã>`; phim trống → `Lỗi: Tên phim không được để trống`; giờ sai (`07:59`, `24:00`, `9:15`, `09:60`, `09-15`, chữ) → `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`; ghế sai → `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| 3. Đặt vé | Mã, số vé `1..10` | `Đặt vé thành công. Còn <k> ghế` | Không có mã → `Lỗi: Không có suất <mã>`; vé sai (`0`, `11`, chữ) → `Lỗi: Số vé phải từ 1 đến 10`; thiếu ghế/hết vé → `Lỗi: Suất <mã> chỉ còn <k> ghế` (không đổi ghế) |
| 4. Thoát | `4` | `Tạm biệt!` | Menu chính ngoài `1–4` → `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

Lặp in menu chính (`1–4`):
- `1`: hiện menu phụ (`1` giờ, `2` ghế) → sai thì báo lỗi; đúng thì gọi `sort_shows` in lịch và số lượt.
- `2`: nhập 4 thông tin → gọi `add_show` (bắt `ValueError` in `Lỗi: ...`).
- `3`: nhập mã, số vé → gọi `book` (bắt `ValueError` in `Lỗi: ...`).
- `4`: in `Tạm biệt!` và thoát. Khác `1–4`: báo lỗi rồi lặp tiếp.

## 3. Hàm so sánh cho hai cách xếp

Suất `[mã, phim, giờ, ghế]`, `a` đứng trước `b` khi:
- **Theo giờ (`"gio"`):** `(a[2], a[0]) < (b[2], b[0])` (giờ tăng dần, cùng giờ theo mã).
- **Theo ghế (`"ghe"`):** `(-a[3], a[0]) < (-b[3], b[0])` (ghế giảm dần, cùng ghế theo mã).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

**Giải thuật:**
1. Sao chép `shows` sang `arr`, `passes = 0`.
2. Với mỗi lượt `i = 0 .. n - 2`: `swapped = False`, `passes += 1`. Duyệt `j = 0 .. n - 2 - i`, nếu `arr[j+1]` đứng trước `arr[j]` thì đổi chỗ và đặt `swapped = True`.
3. Nếu `swapped == False` thì dừng sớm. Trả về `(arr, passes)`.

**Lưu đồ:**
```text
Bắt đầu -> Sao chép shows sang arr, đặt passes = 0
-> Nếu arr rỗng thì trả về (arr, 0) và Kết thúc
-> Lặp từng lượt: đặt swapped = False, passes = passes + 1
-> So sánh từng cặp kề nhau (arr[j], arr[j+1]):
   - Nếu ngược thứ tự thì đổi chỗ và đặt swapped = True
   - Ngược lại thì giữ nguyên
-> Hết lượt, kiểm tra swapped:
   - Nếu swapped == False thì dừng sớm và trả về (arr, passes)
   - Nếu swapped == True thì sang lượt tiếp theo (hết lượt thì trả về (arr, passes))
-> Kết thúc
```

**Chạy tay xếp theo giờ** (đầu vào: `S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50`):

| Lượt | Danh sách sau lượt | `swapped` |
| --- | --- | --- |
| 1 | `S2(09:15), S3(14:00), S4(10:45), S1(19:30), S5(21:50)` | `True` |
| 2 | `S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)` | `True` |
| 3 | `S2(09:15), S4(10:45), S3(14:00), S1(19:30), S5(21:50)` | `False` (dừng) |

**Vì sao lượt 3 không đổi chỗ vẫn phải chạy?** Vì cuối lượt 2 vừa có đổi chỗ nên chưa biết chắc list đã xếp xong, cần chạy thêm lượt 3 để kiểm tra thấy `swapped = False` mới dừng.
