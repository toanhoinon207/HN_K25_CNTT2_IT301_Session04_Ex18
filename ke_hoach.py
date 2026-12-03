
"""Lập kế hoạch tiết kiệm góp tăng dần cho tính năng "Heo đất" của ví MoMo."""


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"."""
    if amount < 0:
        return "-" + money(-amount)
    if amount < 1000:
        return str(amount)
    return money(amount // 1000) + "." + str(amount % 1000).zfill(3)


LIMIT_MONTHS = 600


def savings_schedule(balance, goal, monthly, step):
    """Tạo lịch góp tiền từng tháng cho đến khi đạt mục tiêu."""
    # Kiểm tra dữ liệu không hợp lệ
    if goal <= 0 or balance < 0:
        return None

    # Đã đạt mục tiêu từ đầu
    if balance >= goal:
        return []

    schedule = []
    current_balance = balance
    current_monthly = monthly

    for month in range(1, LIMIT_MONTHS + 1):
        # Chỉ góp khi mức góp lớn hơn 0
        if current_monthly > 0:
            current_balance = current_balance + current_monthly

        # Lưu tháng và số dư cuối tháng
        schedule.append((month, current_balance))

        # Kiểm tra đã đạt mục tiêu chưa
        if current_balance >= goal:
            return schedule

        # Tăng mức góp cho tháng tiếp theo
        current_monthly = current_monthly + step

    # Hết 600 tháng vẫn chưa đạt
    return None


def months_needed(balance, goal, monthly, step):
    """Số tháng cần góp; đã đủ thì 0; không đạt trong 600 tháng thì None."""
    schedule = savings_schedule(balance, goal, monthly, step)

    if schedule is None:
        return None

    return len(schedule)


def plan_message(balance, goal, monthly, step):
    """Thông báo trên màn hình Heo đất."""
    # Kiểm tra dữ liệu không hợp lệ
    if goal <= 0 or balance < 0:
        return "Dữ liệu không hợp lệ."

    schedule = savings_schedule(balance, goal, monthly, step)

    # Đã đủ mục tiêu từ đầu
    if schedule == []:
        return "Đã đủ mục tiêu."

    # Không đạt mục tiêu trong 600 tháng
    if schedule is None:
        return "Không đạt mục tiêu trong 600 tháng, hãy tăng mức góp."

    # Lấy thông tin tháng cuối
    total_months = len(schedule)
    last_balance = schedule[-1][1]
    last_monthly = monthly + (total_months - 1) * step

    return (
        f"Cần {total_months} tháng, tháng cuối góp "
        f"{money(last_monthly)}đ, số dư {money(last_balance)}đ."
    )


if __name__ == "__main__":
    print(plan_message(1000000, 5000000, 800000, 0))
    print(plan_message(0, 10000000, 500000, 100000))
    print(savings_schedule(0, 2000000, 500000, 100000))
    print(plan_message(6000000, 5000000, 800000, 0))
    print(plan_message(0, 3000000, -200000, 100000))
    print(plan_message(0, 5000000, 0, 0))
    print(plan_message(0, 500000000, 100000, 0))
    print(plan_message(0, 0, 100000, 0))
