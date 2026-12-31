# Phân tích và thiết kế: khung giờ đông chuyến của Be

Ký hiệu: `n` là số giờ (dữ liệu mẫu: 24), `k` là số giờ của khung.

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Số chuyến từng giờ | Không có | `<giờ>h: <số> chuyến`, cuối cùng `Có <n> giờ` | Dữ liệu gốc giữ nguyên (bẫy 4) |
| 2. Đông nhất | `k` (chuỗi, đổi sang int) | `Đông nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Bằng nhau: khung sớm nhất (bẫy 1). `k` = 0, 25, chữ, để trống: `Lỗi: Số giờ phải là số nguyên từ 1 đến <n>` (bẫy 3) |
| 3. Vắng nhất | `k` | `Vắng nhất: <s>h-<s+k-1>h, <tổng> chuyến` | Như chức năng 2 |
| 4. Trung bình trượt | `k` | `Trung bình trượt <k> giờ (<m> khung): <các giá trị>` | `k` sai: báo lỗi như trên |
| 5. Thoát | Không có | `Tạm biệt!` | |
| Menu | Lựa chọn (chuỗi) | Chạy chức năng 1 đến 5 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các bẫy còn lại:

- **Bẫy 2:** `k = 1` cho 24 khung, mỗi khung in dạng `8h-8h`. `k = 24` cho đúng một khung `0h-23h`.
- **Bẫy 3, ở hàm nghiệp vụ:** `k` không hợp lệ thì `window_sums` và `moving_average` trả `[]`, còn `busiest` và `quietest` trả `None`.
- **Bẫy 5:** 300.000 giờ với `k` = 100.000 phải xong trong 2 giây, nên mỗi bước chỉ thêm một giờ và bỏ một giờ.

## 2. Luồng chương trình

1. Lấy dữ liệu bằng `make_trips()`.
2. In menu, đọc lựa chọn.
3. Chọn 1: in từng giờ.
4. Chọn 2, 3 hoặc 4: đọc `k` và kiểm tra bằng `check_window`. Sai thì báo lỗi, đúng thì tính và in kết quả.
5. Chọn 5: in `Tạm biệt!` và dừng.
6. Lựa chọn khác: báo không hợp lệ.
7. Quay lại bước 2.

## 3. Các bước, lưu đồ của window_sums; chạy tay k = 3

- **B1.** Nếu `k < 1` hoặc `k > n` thì trả list rỗng.
- **B2.** `total` = tổng `k` giờ đầu; `sums = [total]`.
- **B3.** Cho `s = 1`.
- **B4.** Nếu `s > n - k` thì trả `sums`.
- **B5.** `total = total + trips[s+k-1] - trips[s-1]`.
- **B6.** Thêm `total` vào `sums`, tăng `s` lên 1, quay lại B4.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B{"1 ≤ k ≤ n?"}
    B -- Sai --> C([Trả list rỗng])
    B -- Đúng --> D["total = tổng k giờ đầu<br/>sums = [total]<br/>s = 1"]
    D --> E{"s ≤ n - k?"}
    E -- Sai --> F([Trả sums])
    E -- Đúng --> G["total = total + trips[s+k-1] - trips[s-1]"]
    G --> H["Thêm total vào sums<br/>s = s + 1"]
    H --> E
```

Chạy tay với `k = 3`:

| Khung | Giờ thêm vào | Giờ bỏ ra | Tổng |
|---|---|---|---|
| 0h-2h | 0, 1, 2 (40 + 25 + 15) | không | 80 |
| 1h-3h | 3 (10) | 0 (40) | 80 + 10 - 40 = 50 |
| 2h-4h | 4 (20) | 1 (25) | 50 + 20 - 25 = 45 |
| 3h-5h | 5 (60) | 2 (15) | 45 + 60 - 15 = 90 |
| 4h-6h | 6 (180) | 3 (10) | 90 + 180 - 10 = 260 |

## 4. Số khung; dấu so sánh trong busiest

**Số khung.** Khung bắt đầu ở giờ `s` kết thúc ở giờ `s + k - 1`. Giờ cuối của dữ liệu là `n - 1`, nên `s + k - 1 ≤ n - 1`, suy ra `0 ≤ s ≤ n - k`. Vậy có **`n - k + 1` khung**. Khi `k > n` thì `n - k < 0`, không có giờ bắt đầu nào thỏa mãn, nên không có khung nào.

**Dấu so sánh.** Dùng `>`. Với `k = 1`, giờ 8 và giờ 18 cùng có 510 chuyến. Khi duyệt đến giờ 8, khung tốt nhất là giờ 8. Đến giờ 18, phép so sánh `510 > 510` sai nên vẫn giữ giờ 8. Nếu dùng `>=` thì `510 >= 510` đúng, kết quả bị đổi sang giờ 18 (khung muộn hơn, đúng lỗi của bản cũ). Tương tự, `quietest` dùng `<`.

## 5. Số phép cộng và Big-O

Với `n` = 300.000 và `k` = 100.000, có 200.001 khung.

| Cách | Số phép tính | Big-O |
|---|---|---|
| Bản cũ: cộng lại từng khung | 200.001 × 100.000 = **20.000.100.000** phép cộng | O((n - k + 1) × k), xấu nhất O(n²) khi `k` khoảng n/2 |
| Bản mới: cửa sổ trượt | 100.000 phép cộng cho khung đầu + 200.000 phép cộng khi trượt = **300.000** phép cộng, kèm 200.000 phép trừ | O(n) |

Quy ước đếm: cộng `k` số bắt đầu từ 0 tính là `k` phép cộng. Bản mới thực hiện ít phép cộng hơn khoảng 66.667 lần.

Bộ nhớ của `window_sums` là O(n - k + 1) để lưu tổng các khung. `busiest` và `quietest` gọi `window_sums` rồi duyệt kết quả một lần, nên vẫn là O(n).