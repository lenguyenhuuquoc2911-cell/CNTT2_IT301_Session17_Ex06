def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy k lượt Selection sort (không cần xếp hết list): sau k lượt, k giá thấp nhất ở đầu.
    if k <= 0 or not prices:  # Sửa: k <= 0 (tắt dải/cấu hình âm) hoặc list rỗng thì trả về []
        return []
    arr = prices[:]  # Sửa: chép list để không làm thay đổi thứ tự đăng bán trong prices gốc
    n = len(arr)
    limit = min(k, n)  # Sửa: giới hạn số phần tử trả về không vượt quá số món của shop
    for i in range(min(limit, n - 1)):  # Sửa: chặn số lượt tối đa n - 1 để tránh IndexError khi k > n
        min_index = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_index]:
                min_index = j
        arr[i], arr[min_index] = arr[min_index], arr[i]
    return arr[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
