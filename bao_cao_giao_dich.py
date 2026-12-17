"""Báo cáo khách hàng giao dịch nhiều lần trong ngày cho VPBank: bản cũ chậm và bản mới."""
import timeit


def make_transactions():
    """Có sẵn. Giao dịch mẫu: (mã khách, số tiền)."""
    return [("KH01", 500000), ("KH02", 120000), ("kh01 ", 300000), ("KH03", 0), ("KH02", 80000),
            ("KH01", 200000), ("KH04", 1000000), ("KH03", 50000), ("KH02", -5000), ("KH02", 70000)]


def report_slow(transactions, k):
    """Có sẵn. Bản cũ: (khách, số giao dịch hợp lệ, tổng tiền) của khách có ít nhất k giao dịch hợp lệ (số tiền > 0),
    theo thứ tự khách xuất hiện lần đầu (kể cả lần đầu là giao dịch lỗi). Ngưỡng sai báo ValueError."""
    if not isinstance(k, int) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")
    customers = []
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in customers:
            customers.append(code)
    result = []
    for code in customers:
        count = total = 0
        for customer, amount in transactions:
            if customer.strip().upper() == code and amount > 0:
                count += 1
                total += amount
        if count >= k:
            result.append((code, count, total))
    return result


def report_fast(transactions, k):
    """Bản mới: cùng kết quả, cùng lỗi với report_slow, một lượt qua dữ liệu."""
    # Kiểm tra trước giống bản cũ (bool được xem là int theo isinstance).
    if not isinstance(k, int) or k < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")

    counts = {}
    totals = {}
    order = []
    for customer, amount in transactions:
        code = customer.strip().upper()
        if code not in counts:
            # Lưu thứ tự ngay cả khi giao dịch đầu tiên không hợp lệ.
            order.append(code)
        counts.setdefault(code, 0)
        totals.setdefault(code, 0)
        if amount > 0:
            counts[code] += 1
            totals[code] += amount

    return [(code, counts[code], totals[code]) for code in order if counts[code] >= k]


def add_transaction(transactions, customer_text, amount_text):
    """Thêm giao dịch nhập tay; trả mã khách đã chuẩn hóa."""
    import re

    code = customer_text.strip().upper()
    if re.fullmatch(r"KH[0-9]{2,6}", code) is None:
        raise ValueError("Mã khách phải là KH và 2 đến 6 chữ số")
    amount_value = amount_text.strip()
    if not amount_value.isascii() or not amount_value.isdigit() or int(amount_value) <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")
    transactions.append((code, int(amount_value)))
    return code


def parse_k(text):
    """Ngưỡng từ chuỗi nhập."""
    try:
        value = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên") from None
    if value < 1:
        raise ValueError("Ngưỡng phải là số nguyên từ 1 trở lên")
    return value


def workload(n):
    """Có sẵn. n giao dịch của n // 4 khách."""
    return [("KH%05d" % (i % (n // 4)), 1000 + i % 7) for i in range(n)]


def benchmark(sizes):
    """Mỗi n: (n, ms bản cũ, ms bản mới) với k = 3."""
    results = []
    for n in sizes:
        transactions = workload(n)
        old_ms = timeit.timeit(lambda: report_slow(transactions, 3), number=1) * 1000
        new_ms = timeit.timeit(lambda: report_fast(transactions, 3), number=1) * 1000
        results.append((n, old_ms, new_ms))
    return results
