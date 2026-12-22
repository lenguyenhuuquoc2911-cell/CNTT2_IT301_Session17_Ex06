# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Chạy tay mã hiện tại với `prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`) và `k = 3`:

| Lượt | min_index | List sau lượt |
|---|---|---|
| `i = 0` | `7` (`prices[7] = 75`) → đổi chỗ `prices[0]` (`259`) và `prices[7]` (`75`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 1` | `1` (`prices[1] = 99`; do dùng `<` nghiêm ngặt nên giữ chỉ số `1`, không đổi sang `99` ở chỉ số `5`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 2` | `5` (`prices[5] = 99`) → đổi chỗ `prices[2]` (`149`) và `prices[5]` (`99`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

**Vì sao kết quả `[75, 99, 99]` đúng mà trang shop vẫn bị lỗi?**
Vì sau 3 lượt Selection sort, 3 phần tử nhỏ nhất (`75`, `99`, `99`) đúng là đã nằm ở 3 vị trí đầu nên `prices[:3]` trả về `[75, 99, 99]`. Tuy nhiên, hàm lại thực hiện hoán đổi **trực tiếp trên list `prices` gốc**. Hệ quả là các phần tử `259` bị đẩy xuống chỉ số `7`, `149` bị đẩy sang chỉ số `5`, khiến danh sách `prices` của trang shop biến thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`, làm hỏng hoàn toàn thứ tự đăng bán ban đầu.

## 2. Lỗi đổi list gốc

- **Dòng làm list gốc bị đổi:** dòng 9 trong hàm `cheapest_k` của mã cũ:
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  Trong Python, `list` là kiểu dữ liệu thay đổi được (*mutable*) và hàm nhận tham chiếu tới chính list truyền vào. Việc hoán đổi trực tiếp trên `prices` làm thay đổi luôn biến `prices` ở ngoài hàm.
- **Cách sửa mà vẫn giữ đúng giải thuật:** sao chép list gốc sang một list mới trước khi sắp xếp (`arr = prices[:]`), chạy tối đa `k` lượt Selection sort trên `arr`, rồi trả về lát cắt `arr[:limit]`. Khi đó `prices` ban đầu hoàn toàn không bị động tới, còn giải thuật vẫn giữ nguyên là `k` lượt Selection sort (không dùng `sort()` hay `sorted()`).

## 3. Lỗi với k âm

- **Với `k = -2`, vòng `for i in range(-2):` chạy mấy lượt?**
  `range(-2)` là dãy rỗng nên vòng lặp chạy **0 lượt**.
- **`prices[:-2]` trả về gì?**
  Trong Python, chỉ số cắt âm được tính ngược từ cuối list, nên `prices[:-2]` lấy **toàn bộ phần tử trừ 2 phần tử cuối**.
  - Trong kịch bản chạy thử của mã cũ (do `prices` đã bị lệnh gọi `cheapest_k(prices, 3)` trước đó sửa thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`), `prices[:-2]` trả về 7 giá: `[75, 99, 99, 389, 129, 149, 459]`.
  - Nếu gọi độc lập trên list gốc chưa bị sửa `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `prices[:-2]` cũng sẽ trả về 7 giá: `[259, 99, 149, 389, 129, 99, 459]`.
- **Vì sao `k = 0` lại tình cờ đúng?**
  Vì `range(0)` chạy 0 lượt và lát cắt `prices[:0]` luôn trả về list rỗng `[]`. Thực chất mã cũ chưa hề kiểm tra điều kiện `k <= 0` theo đặc tả; chỉ riêng `k = 0` vô tình khớp kết quả mong đợi, còn `k < 0` làm lộ ngay lỗi cắt chỉ số âm.
- **Cách sửa:** thêm `if k <= 0 or not prices: return []` ở ngay đầu hàm.

## 4. Lỗi khi k lớn hơn số món

Với list 4 món `[120, 80, 95, 60]` (`len(prices) = 4`, chỉ số hợp lệ `0..3`) và `k = 10`:

- **Lượt `i = 0`:** `min_index = 3` → `[60, 80, 95, 120]`.
- **Lượt `i = 1`:** `min_index = 1` → `[60, 80, 95, 120]`.
- **Lượt `i = 2`:** `min_index = 2` → `[60, 80, 95, 120]`.
- **Lượt `i = 3`:** vòng trong `range(4, 4)` rỗng, `min_index = 3` → `[60, 80, 95, 120]`.
- **Lượt `i = 4` (lượt thứ 5):** lỗi **`IndexError: list index out of range`** xảy ra ngay tại **dòng 9**:
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  **Vì sao:** `range(k)` chạy từ `0` đến `9` mà không chặn theo độ dài list `n = 4`. Khi `i = 4`, vòng lặp trong `range(5, 4)` rỗng nên `min_index` giữ nguyên `4`; tới dòng 9, Python truy cập `prices[4]` vượt quá chỉ số lớn nhất là `3` nên chương trình dừng đột ngột.

- **Cách sửa:** đặt `limit = min(k, n)` và chỉ lặp `for i in range(min(limit, n - 1)):` (lượt `i = n - 1` không còn phần tử nào phía sau để so sánh), sau đó trả về `arr[:limit]`.

## 5. Số phép so sánh của k lượt

Với `n` món hàng và `0 < k <= n - 1`, ở lượt `i` (`0, 1, ..., k - 1`), vòng trong thực hiện `n - 1 - i` phép so sánh `arr[j] < arr[min_index]`:

$$
(n - 1) + (n - 2) + \dots + (n - k) = k \cdot n - rac{k(k + 1)}{2} = rac{k(2n - k - 1)}{2}
$$

*(Nếu `k >= n`, do đã chặn số lượt tối đa ở `n - 1`, tổng số phép so sánh bằng `n(n - 1) / 2`.)*

**Tính cho `n = 2.000`, `k = 5`:**

- **Chạy `k = 5` lượt:** `1.999 + 1.998 + 1.997 + 1.996 + 1.995 =` **`9.985` phép so sánh** *(kiểm chứng bằng công thức: `5 × (4.000 - 5 - 1) / 2 = 5 × 3.994 / 2 = 9.985`)*.
- **Xếp cả list bằng Selection sort:** `n(n - 1) / 2 = 2.000 × 1.999 / 2 =` **`1.999.000` phép so sánh**.
- **So sánh:** chạy 5 lượt tiết kiệm **`1.989.015` phép so sánh** — chỉ bằng **`0,4995%`** (khoảng **0,5%**) và ít hơn khoảng **`200,2` lần** so với xếp cả list.

## 6. Khi nào chạy k lượt

- **Nên chạy `k` lượt Selection sort** khi **`k` rất nhỏ so với `n`** (`k << n`, chẳng hạn shop có hàng nghìn món nhưng dải Giá tốt chỉ hiện 3–6 món). Lúc đó chi phí là `O(k · n)`, thấp hơn rất nhiều so với `O(n²)` của Selection sort cả list và thậm chí cạnh tranh/tốt hơn `O(n log n)` của cách xếp toàn bộ bằng `sorted()` khi `k` là hằng số nhỏ (ví dụ `k = 5 < log₂(2.000) ≈ 11`).
- **Không nên dùng `k` lượt Selection sort** khi `k` lớn (tỷ lệ với `n`, ví dụ `k = n / 2` hoặc `k` gần `n`): với `n = 2.000, k = 1.000`, số phép so sánh đã là `1.499.500` (~**75%** so với `1.999.000` của xếp cả list, vẫn mang độ phức tạp `O(n²)`). Lúc này dùng `sorted(prices)[:k]` (`O(n log n)`) nhanh hơn hẳn.
- **Có khi nào hai cách tốn như nhau không?** **Có.** Khi **`k >= n - 1`** (tức `k = n - 1`, `k = n`, hoặc `k > n` đã giới hạn theo `n`), chạy `k` lượt Selection sort thực hiện đúng `n(n - 1) / 2` phép so sánh, **y hệt** xếp cả list bằng Selection sort. (Trường hợp `k = n - 1`, sau khi đặt xong `n - 1` giá nhỏ nhất thì phần tử cuối cùng tự động là giá lớn nhất.)

## 7. Bộ nhớ phụ

- **Bộ nhớ phụ sau khi sửa:** **`O(n)`** theo `n`, vì dòng `arr = prices[:]` tạo một bản sao nông chứa đủ `n` phần tử của `prices` (cùng lát cắt kết quả `arr[:limit]` có kích thước tối đa `k <= n`, tổng cộng vẫn là `O(n)`).
- **Cách giữ list gốc mà không chép cả list (chỉ nêu ý):**
  1. **Lưu chỉ số các phần tử đã chọn (cỡ `O(k)`):** chạy `k` lượt tìm giá nhỏ nhất trong `prices` nhưng bỏ qua các chỉ số đã có trong tập `chosen_indices`, mỗi lượt thêm chỉ số tìm được vào `chosen_indices` và thêm giá đó vào list `result`. Cách này bám sát ý tưởng Selection sort `k` lượt, không sửa `prices` và chỉ tốn **`O(k)`** bộ nhớ phụ.
  2. **Giữ một vùng đệm `k` giá nhỏ nhất khi duyệt 1 lượt (cỡ `O(k)`):** duyệt qua `prices` từ đầu đến cuối, duy trì list `result` (hoặc max-heap) tối đa `k` giá nhỏ nhất đã gặp; gặp giá nhỏ hơn phần tử lớn nhất trong `result` thì thay thế. Vừa không đụng `prices`, vừa chỉ dùng **`O(k)`** bộ nhớ phụ (rất lợi khi `k = 5`, `n = 2.000`).

*(Lưu ý: nếu tạo list chỉ số `[0, 1, ..., n - 1]` rồi sắp xếp chỉ số thì vẫn tốn `O(n)` bộ nhớ phụ chứ không giảm xuống `O(k)`.)*

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `cheapest_k([], 3)` | `[]` | `[]` |
| `k = 0`: `cheapest_k([259, 99, 149, 389, 129, 99, 459, 75, 199], 0)` | `[]` (list gốc giữ nguyên) | `[]` (list gốc giữ nguyên) |
| `k` âm: `cheapest_k([259, 99, 149, 389, 129, 99, 459, 75, 199], -2)` | `[]` (list gốc giữ nguyên) | `[]` (list gốc giữ nguyên) |
| `k` lớn hơn số món: `cheapest_k([120, 80, 95, 60], 10)` | `[60, 80, 95, 120]` (list gốc giữ nguyên) | `[60, 80, 95, 120]` (list gốc giữ nguyên) |
| Giá trùng nhau: `cheapest_k([99, 75, 99, 75, 120], 4)` | `[75, 75, 99, 99]` (list gốc giữ nguyên) | `[75, 75, 99, 99]` (list gốc giữ nguyên) |
