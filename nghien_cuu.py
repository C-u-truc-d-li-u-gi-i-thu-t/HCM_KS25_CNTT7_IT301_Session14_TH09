"""So sánh dict, defaultdict và Counter trên cùng 400.000 giao dịch.

Chạy: python nghien_cuu.py
"""
from collections import Counter, defaultdict
import timeit

from bao_cao_giao_dich import report_fast, report_slow


def report_defaultdict(transactions, k):
    """Bản một lượt dùng defaultdict để lưu số lần và tổng tiền."""
    counts = defaultdict(int)
    totals = defaultdict(int)
    order = []
    seen = set()
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in seen:
            seen.add(code)
            order.append(code)
        if amount > 0:
            counts[code] += 1
            totals[code] += amount
    return [(code, counts[code], totals[code]) for code in order if counts[code] >= k]


def report_counter(transactions, k):
    """Bản dùng Counter đếm giao dịch hợp lệ và defaultdict cộng tiền."""
    counts = Counter()
    totals = defaultdict(int)
    order = []
    seen = set()
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in seen:
            seen.add(code)
            order.append(code)
        if amount > 0:
            counts[code] += 1
            totals[code] += amount
    return [(code, counts[code], totals[code]) for code in order if counts[code] >= k]


def main():
    # 100 khách giúp đo cả bản cũ trên đủ 400.000 dòng trong thời gian thực tế.
    transactions = [
        ("KH%04d" % (index % 100), 1000 + index % 7 if index % 17 else 0)
        for index in range(400_000)
    ]
    expected = report_fast(transactions, 4)
    assert report_defaultdict(transactions, 4) == expected
    assert report_counter(transactions, 4) == expected

    methods = (
        ("dict (report_fast)", lambda: report_fast(transactions, 4)),
        ("defaultdict", lambda: report_defaultdict(transactions, 4)),
        ("Counter", lambda: report_counter(transactions, 4)),
    )
    print("400.000 giao dịch, 100 khách, k=4")
    print("Cách | thời gian (ms)")
    for label, task in methods:
        elapsed = timeit.timeit(task, number=3) * 1000 / 3
        print(f"{label} | {elapsed:.2f}")

    # Đo bản cũ trên cùng dữ liệu; độ phức tạp tỷ lệ n*m với m=100.
    old_ms = timeit.timeit(lambda: report_slow(transactions, 4), number=1) * 1000
    print(f"Bản cũ trên cùng dữ liệu | {old_ms:.2f}")
    print("3 khách có nhiều giao dịch hợp lệ nhất:")
    for code, count in Counter(
        customer.strip().upper()
        for customer, amount in transactions
        if amount > 0
    ).most_common(3):
        total = sum(
            amount for customer, amount in transactions
            if customer.strip().upper() == code and amount > 0
        )
        print(f"{code}: {count} giao dịch, {total:,}".replace(",", "."))


if __name__ == "__main__":
    main()
