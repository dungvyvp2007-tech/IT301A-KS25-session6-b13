def busiest_window_v1(trips, k):
    """Tìm khung k giờ liên tiếp có tổng chuyến lớn nhất bằng cách cộng trực tiếp từng khung.

    Ý tưởng: Với mỗi vị trí bắt đầu hợp lệ, cộng dồn lần lượt k phần tử liên tiếp
    từ danh sách đầu vào (không tạo lát cắt, không sửa list gốc). Khi có tổng bằng
    tổng lớn nhất hiện tại, giữ khung xuất hiện sớm hơn bằng so sánh nghiêm ngặt (>).
    Độ phức tạp thời gian: O(n * k), với n = len(trips).
    Độ phức tạp bộ nhớ phụ: O(1).
    """
    n = len(trips)
    if k <= 0 or k > n:
        return None

    best_start = 0
    best_sum = 0
    for offset in range(k):
        best_sum += trips[offset]

    # Duyệt từng giờ bắt đầu từ 1 đến n - k; dùng '>' để ưu tiên khung sớm hơn khi hòa
    for start in range(1, n - k + 1):
        current_sum = 0
        for offset in range(k):
            current_sum += trips[start + offset]
        if current_sum > best_sum:
            best_sum = current_sum
            best_start = start

    return (best_start, best_sum)


def busiest_window_v2(trips, k):
    """Tìm khung k giờ liên tiếp có tổng chuyến lớn nhất bằng kỹ thuật cửa sổ trượt.

    Ý tưởng: Tính tổng của khung đầu tiên gồm k giờ, sau đó trượt cửa sổ sang phải
    bằng cách cộng phần tử mới đi vào và trừ phần tử cũ rời khỏi cửa sổ, không dùng
    sum() trên lát cắt và không sửa danh sách đầu vào. Chỉ cập nhật khi tổng mới
    lớn hơn hẳn tổng tốt nhất để giữ khung sớm hơn khi bằng nhau.
    Độ phức tạp thời gian: O(n), với n = len(trips).
    Độ phức tạp bộ nhớ phụ: O(1).
    """
    n = len(trips)
    if k <= 0 or k > n:
        return None

    window_sum = 0
    for idx in range(k):
        window_sum += trips[idx]

    best_sum = window_sum
    best_start = 0

    # Trượt cửa sổ: mỗi bước thêm trips[idx] và bớt trips[idx - k] trong O(1)
    for idx in range(k, n):
        window_sum = window_sum + trips[idx] - trips[idx - k]
        if window_sum > best_sum:
            best_sum = window_sum
            best_start = idx - k + 1

    return (best_start, best_sum)


def window_message(trips, k):
    """Tạo thông báo khung giờ cao điểm dựa trên giải pháp cửa sổ trượt (v2).

    Ý tưởng: Kiểm tra điều kiện hợp lệ của k và độ dài dữ liệu trips để xuất đúng
    thông báo nghiệp vụ; khi hợp lệ thì gọi busiest_window_v2 để đạt hiệu năng O(n).
    Độ phức tạp thời gian: O(n), với n = len(trips).
    Độ phức tạp bộ nhớ phụ: O(1).
    """
    if k <= 0:
        return "Độ dài khung giờ phải lớn hơn 0."

    if k > len(trips):
        return f"Chưa đủ dữ liệu: cần ít nhất {k} giờ."

    start_hour, total_trips = busiest_window_v2(trips, k)
    end_hour = start_hour + k - 1
    return (
        f"Cao điểm {k} giờ: từ giờ thứ {start_hour} đến giờ thứ {end_hour}, "
        f"{total_trips} chuyến."
    )


if __name__ == "__main__":
    day_trips = [
        12, 8, 5, 4, 6, 20, 45, 60, 38, 25, 30, 41,
        50, 33, 28, 31, 47, 66, 58, 40, 27, 22, 18, 15,
    ]
    print(window_message(day_trips, 3))
    print(window_message(day_trips, 1))
    print(window_message([5, 9, 9, 5], 2))
    print(window_message(day_trips[:2], 3))
    print(window_message(day_trips, 0))

    # Dữ liệu 20 năm: 175.200 giờ, khung 1.000 giờ
    twenty_years_trips = [50] * 175_200
    for i in range(8, 88):
        twenty_years_trips[i] += 1
    print(window_message(twenty_years_trips, 1000))