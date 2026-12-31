"""Tìm kỳ nghỉ k đêm liên tiếp rẻ nhất trong bảng giá từng đêm trên iVIVU: cửa sổ trượt."""

def window_totals(nightly, k):
    """Tổng giá của mọi kỳ nghỉ k đêm liên tiếp; k > số đêm trả []; k <= 0 báo ValueError."""
    if k <= 0:
        raise ValueError("số đêm phải lớn hơn 0")

    n = len(nightly)
    if n == 0 or k > n:
        return []

    current_sum = sum(nightly[:k])
    totals = [current_sum]
    for i in range(k, n):
        current_sum = current_sum + nightly[i] - nightly[i - k]
        totals.append(current_sum)
    return totals

def cheapest_stay(nightly, k):
    """Trả (ngày nhận phòng, tổng giá) của kỳ nghỉ k đêm rẻ nhất, bằng giá thì lấy ngày sớm nhất."""
    totals = window_totals(nightly, k)
    if not totals:
        return None

    best_day = 0
    best_total = totals[0]
    for day in range(1, len(totals)):
        if totals[day] < best_total:
            best_total = totals[day]
            best_day = day
    return best_day, best_total

def stays_within(nightly, k, budget):
    """List ngày nhận phòng (tăng dần) của các kỳ nghỉ k đêm có tổng giá không vượt ngân sách."""
    totals = window_totals(nightly, k)
    return [day for day, total in enumerate(totals) if total <= budget]

def stay_report(nightly, k, budget):
    """Hai dòng báo cáo cho khách; bảng giá không đủ k đêm thì trả một dòng thông báo."""
    totals = window_totals(nightly, k)
    if not totals:
        return [f"{k} đêm: bảng giá chỉ có {len(nightly)} đêm"]

    best_day, best_total = cheapest_stay(nightly, k)
    within_days = stays_within(nightly, k, budget)
    within_text = ", ".join(str(day) for day in within_days) if within_days else "không có ngày nào"

    return [
        f"{k} đêm rẻ nhất: nhận ngày {best_day}, tổng {best_total}",
        f"Vừa ngân sách {budget}: nhận ngày {within_text}",
    ]

if __name__ == "__main__":
    nightly = [800, 800, 950, 1200, 1200, 800, 750, 750, 800, 950, 1300, 1300, 850, 700]
    for k, budget in [(3, 2500), (3, 2000), (14, 14000), (15, 9999)]:
        for line in stay_report(nightly, k, budget):
            print(line)
    try:
        stay_report(nightly, 0, 1000)
    except ValueError as error:
        print("Lỗi:", error)
