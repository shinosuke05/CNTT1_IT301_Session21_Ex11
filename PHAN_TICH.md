# Phân tích và thiết kế: kỳ nghỉ k đêm rẻ nhất

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `window_totals` | `nightly`: `list[int]`, `k`: `int` | `list[int]`: tổng `k` đêm liên tiếp, phần tử `d` là nhận phòng ngày `d` | `k <= 0`: `ValueError("số đêm phải lớn hơn 0")`; `k > len(nightly)` hoặc `nightly` rỗng: `[]`; `k == 1`: bản sao `nightly`; `k == n`: `[sum(nightly)]` |
| `cheapest_stay` | `nightly`: `list[int]`, `k`: `int` | `tuple[int, int] \| None`: `(ngày_nhận, tổng_giá)` rẻ nhất | `k <= 0`: báo `ValueError`; không có kỳ nghỉ (`k > n` hoặc rỗng): `None`; bằng tổng: lấy ngày nhỏ nhất |
| `stays_within` | `nightly`: `list[int]`, `k`: `int`, `budget`: `int` | `list[int]`: danh sách ngày nhận phòng tăng dần có tổng `<= budget` | `k <= 0`: báo `ValueError`; không có kỳ nghỉ: `[]`; không ngày nào vừa ngân sách: `[]` |
| `stay_report` | `nightly`: `list[int]`, `k`: `int`, `budget`: `int` | `list[str]`: 2 dòng (`<k> đêm rẻ nhất...`, `Vừa ngân sách <budget>...`) | `k <= 0`: báo `ValueError`; `k > n` hoặc rỗng: `[f"{k} đêm: bảng giá chỉ có {n} đêm"]`; không ngày vừa: `f"Vừa ngân sách {budget}: nhận ngày không có ngày nào"` |

## 2. Quy trình bốn bước
- Tính lại từ đầu: với mỗi ngày `d` từ `0` đến `n - k`, tính `sum(nightly[d:d + k])`, tốn $O(n \cdot k)$.
- Phần việc lặp thừa: hai cửa sổ liền nhau `d` và `d + 1` trùng nhau `k - 1` đêm (`nightly[d + 1 ... d + k - 1]`).
- Kỹ thuật bỏ phần lặp: cửa sổ trượt kích thước cố định; khi dịch sang phải, chỉ cộng `nightly[i]` và trừ `nightly[i - k]`.
- Cách đối chiếu: so sánh trực tiếp `window_totals`, `cheapest_stay`, `stays_within` với bản vét cạn `sum(a[i:i + 
k])` trên bộ sinh ngẫu nhiên và kiểm tra thời gian với `n = 365.000, k = 90.000`.

## 3. Giải thuật window_totals và lưu đồ
- B1: Nếu `k <= 0`, ném `ValueError("số đêm phải lớn hơn 0")`.
- B2: Đặt `n = len(nightly)`. Nếu `n == 0` hoặc `k > n`, trả về `[]`.
- B3: Tính `current_sum = sum(nightly[:k])`, khởi tạo `totals = [current_sum]`.
- B4: Lặp `i` từ `k` đến `n - 1`: cập nhật `current_sum = current_sum + nightly[i] - nightly[i - k]`, thêm vào `totals`.
- B5: Trả về `totals`.

## 4. Chạy tay k = 3

| i | Thêm nightly[i] | Bớt nightly[i - 3] | Tổng mới | Ngày nhận phòng |
|---|---|---|---|---|
| 3 | 1200 | 800 | 2950 | 1 |
| 4 | 1200 | 800 | 3350 | 2 |
| 5 | 800 | 950 | 3200 | 3 |
| 6 | 750 | 1200 | 2750 | 4 |
| 7 | 750 | 1200 | 2300 | 5 |
| 8 | 800 | 800 | 2300 | 6 |

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `nightly` kịch bản, `k = 3, budget = 2500` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2500: nhận ngày 5, 6, 7"]` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2500: nhận ngày 5, 6, 7"]` |
| `nightly` kịch bản, `k = 3, budget = 2000` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]` | `["3 đêm rẻ nhất: nhận ngày 5, tổng 2300", "Vừa ngân sách 2000: nhận ngày không có ngày nào"]` |
| `nightly` kịch bản, `k = 14, budget = 14000` | `["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]` | `["14 đêm rẻ nhất: nhận ngày 0, tổng 13150", "Vừa ngân sách 14000: nhận ngày 0"]` |
| `nightly` kịch bản, `k = 15, budget = 9999` | `["15 đêm: bảng giá chỉ có 14 đêm"]` | `["15 đêm: bảng giá chỉ có 14 đêm"]` |
| `nightly` kịch bản, `k = 0, budget = 1000` | `ValueError("số đêm phải lớn hơn 0")` | `ValueError("số đêm phải lớn hơn 0")` |
| `n = 365.000, k = 90.000` | Chạy `< 2 giây`, trả `(day, total)` | Đạt yêu cầu |

## 6. Độ phức tạp, số phép cộng
- Tính lại từ đầu: thời gian $O(n \cdot k)$, không gian phụ $O(n - k + 1)$ cho kết quả. Với $n = 365.000, k = 90.000$: $(365.000 - 90.000 + 1) \times 90.000 \approx 2{,}475 \times 10^{10}$ phép cộng.
- Cửa sổ trượt: thời gian $O(n)$, không gian phụ $O(n - k + 1)$ cho `window_totals`. Với $n = 365.000, k = 90.000$: $(90.000 - 1) + 2 \times (365.000 - 90.000) \approx 639.999$ phép cộng/trừ.