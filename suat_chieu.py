"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    cleaned = str(text).strip()
    error_msg = "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    # Kiểm tra đúng định dạng 5 ký tự HH:MM với chữ số ASCII
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError(error_msg)
    hour_part, minute_part = cleaned[:2], cleaned[3:]
    if not all("0" <= ch <= "9" for ch in hour_part + minute_part):
        raise ValueError(error_msg)
    hour, minute = int(hour_part), int(minute_part)
    if hour < 8 or hour > 23 or minute > 59:
        raise ValueError(error_msg)
    return cleaned


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target_code = str(code).strip().upper()
    for show in shows:
        if show[0].upper() == target_code:
            return show
    raise ValueError(f"Không có suất {target_code}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    clean_code = str(code).strip().upper()
    if not clean_code or any(show[0].upper() == clean_code for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {clean_code}")

    clean_film = str(film).strip()
    if not clean_film:
        raise ValueError("Tên phim không được để trống")

    clean_time = check_time(time_text)

    try:
        seats = int(str(seats_text).strip())
    except ValueError:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if seats < 0 or seats > 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([clean_code, clean_film, clean_time, seats])
    return clean_code


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    if mode not in ("gio", "ghe"):
        raise ValueError("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")

    # Sao chép để không sửa lịch gốc
    arr = [row[:] for row in shows]
    n = len(arr)
    passes = 0

    for i in range(n - 1):
        swapped = False
        passes += 1
        for j in range(n - 1 - i):
            a = arr[j]
            b = arr[j + 1]
            # Kiểm tra cặp kề nhau (a, b) có ngược thứ tự không
            if mode == "gio":
                need_swap = a[2] > b[2] or (a[2] == b[2] and a[0] > b[0])
            else:
                need_swap = a[3] < b[3] or (a[3] == b[3] and a[0] > b[0])

            if need_swap:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break

    return arr, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)

    try:
        qty = int(str(qty_text).strip())
    except ValueError:
        raise ValueError("Số vé phải từ 1 đến 10")
    if qty < 1 or qty > 10:
        raise ValueError("Số vé phải từ 1 đến 10")

    if qty > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")

    show[3] -= qty
    return show[3]
