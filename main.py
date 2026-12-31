"""Be Peak Hours CLI: chương trình menu xem khung giờ đông chuyến."""

from chuyen_theo_gio import (busiest, check_window, make_trips, moving_average,
                             quietest)

MENU = """===== BE - KHUNG GIỜ ĐÔNG CHUYẾN =====
1. Xem số chuyến từng giờ
2. Khung giờ đông nhất
3. Khung giờ vắng nhất
4. Trung bình trượt
5. Thoát"""


def show_trips(trips):
    """Chức năng 1: in số chuyến từng giờ."""
    for hour, count in enumerate(trips):
        print(f"{hour}h: {count} chuyến")
    print(f"Có {len(trips)} giờ")


def read_window(hours):
    """Nhập số giờ của khung; nhập sai thì in lỗi và trả None."""
    text = input("Số giờ của khung: ")
    try:
        return check_window(text, hours)
    except ValueError:
        # in thông báo của đề, kể cả với ký tự như "²" (isdigit đúng nhưng int lỗi)
        print(f"Lỗi: Số giờ phải là số nguyên từ 1 đến {hours}")
        return None


def show_window(label, trips, find_window):
    """Chức năng 2 và 3: in khung tìm được bằng hàm find_window."""
    k = read_window(len(trips))
    if k is None:
        return
    start, total = find_window(trips, k)
    print(f"{label}: {start}h-{start + k - 1}h, {total} chuyến")


def show_average(trips):
    """Chức năng 4: in trung bình trượt."""
    k = read_window(len(trips))
    if k is None:
        return
    averages = moving_average(trips, k)
    values = " ".join(f"{value:.1f}" for value in averages)
    print(f"Trung bình trượt {k} giờ ({len(averages)} khung): {values}")


def main():
    trips = make_trips()
    try:
        while True:
            print(MENU)
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                show_trips(trips)
            elif choice == "2":
                show_window("Đông nhất", trips, busiest)
            elif choice == "3":
                show_window("Vắng nhất", trips, quietest)
            elif choice == "4":
                show_average(trips)
            elif choice == "5":
                print("Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            print()
    except (EOFError, KeyboardInterrupt):
        # hết dữ liệu nhập hoặc bấm Ctrl+C: thoát êm, không báo lỗi
        print("\nTạm biệt!")


if __name__ == "__main__":
    main()