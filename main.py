"""Chương trình menu dòng lệnh báo cáo giao dịch VPBank. Chạy: python main.py"""
from bao_cao_giao_dich import make_transactions, report_fast, add_transaction, parse_k, benchmark

SIZES = (2000, 4000, 8000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VPBANK - BÁO CÁO GIAO DỊCH =====")
    print("1. Xem số giao dịch")
    print("2. Thêm giao dịch")
    print("3. Báo cáo khách giao dịch nhiều lần")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    transactions = make_transactions()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            print(f"Đang có {len(transactions)} giao dịch.")
        elif choice == "2":
            try:
                customer = input("Mã khách: ")
                amount = input("Số tiền: ")
                code = add_transaction(transactions, customer, amount)
                print(f"Đã thêm giao dịch của {code}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            try:
                threshold = parse_k(input("Ngưỡng số giao dịch: "))
                rows = report_fast(transactions, threshold)
                if rows:
                    for code, count, total in rows:
                        formatted_total = f"{total:,}".replace(",", ".")
                        print(f"{code}: {count} giao dịch, {formatted_total}đ")
                else:
                    print("Không có khách nào đạt ngưỡng.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "4":
            print("n | bản cũ (ms) | bản mới (ms)")
            for n, old_ms, new_ms in benchmark(SIZES):
                print(f"{n} | {old_ms:.1f} | {new_ms:.2f}")
        elif choice == "5":
            print("Đã xuất báo cáo. Tạm biệt!")
            return
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
