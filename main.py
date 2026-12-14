"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def read_positive_int(prompt):
    """Đọc số nguyên dương k; sai báo ValueError."""
    raw = input(prompt).strip()
    if not raw.isdigit():
        raise ValueError("Số phiên phải là số nguyên dương")
    k = int(raw)
    if k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    return k


def handle_add(prices):
    """Chức năng 1"""
    text = input("Giá đóng cửa (đồng): ")
    total = add_price(prices, text)
    print(f"Đã thêm phiên {total}.")


def handle_recent(prices):
    """Chức năng 2"""
    k = read_positive_int("Số phiên: ")
    recent, avg = recent_average(prices, k)
    if avg is None:
        print("Chưa có dữ liệu phiên giao dịch.")
        return
    print(", ".join(money(p) for p in recent))
    print(f"Trung bình {len(recent)} phiên: {money(avg)}")


def handle_best_trade(prices):
    """Chức năng 3"""
    trade = best_trade(prices)
    if trade is None:
        print("Không có cách mua bán nào có lãi.")
        return
    buy_day, sell_day, profit = trade
    print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {money(profit)} mỗi cổ phiếu.")


def handle_benchmark():
    """Chức năng 4"""
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        if prev_ms is not None and prev_ms > 0:
            ms_col = f"{ms:.2f} (x{ms / prev_ms:.1f})"
        else:
            ms_col = f"{ms:.2f}"
        print(f"{n} | {ms_col} | {size_bytes}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        try:
            if choice == "1":
                handle_add(prices)
            elif choice == "2":
                handle_recent(prices)
            elif choice == "3":
                handle_best_trade(prices)
            elif choice == "4":
                handle_benchmark()
            elif choice == "5":
                print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as err:
            print(f"Lỗi: {err}")


if __name__ == "__main__":
    main()