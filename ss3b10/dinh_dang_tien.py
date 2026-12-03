"""Định dạng số tiền hiển thị trên biên lai chuyển tiền ví MoMo."""


def format_money(amount):
    """Chuỗi số tiền nguyên amount có dấu chấm ngăn cách hàng nghìn, ví dụ 1234567 thành "1.234.567"; số âm có dấu "-" ở đầu."""
    # Xử lý số âm trước khi đệ quy để các bước sau chỉ làm việc với số không âm
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số nhỏ hơn 1.000 không cần dấu chấm ngăn cách
    if amount < 1000:
        return str(amount)

    # Phần ghép: định dạng phần đầu và nối với 3 chữ số cuối (đệm đủ số 0 ở đầu)
    head_str = format_money(amount // 1000)
    remainder = amount % 1000
    if remainder < 10:
        tail_str = "00" + str(remainder)
    elif remainder < 100:
        tail_str = "0" + str(remainder)
    else:
        tail_str = str(remainder)

    return head_str + "." + tail_str


def receipt_line(name, amount):
    """Dòng biên lai: tên người nhận đã bỏ khoảng trắng thừa và số tiền kèm "đ"; tên trống ghi "Không rõ người nhận"."""
    clean_name = name.strip() if name is not None else ""
    if not clean_name:
        clean_name = "Không rõ người nhận"
    return f"Chuyển tiền cho {clean_name}: {format_money(amount)}đ"


if __name__ == "__main__":
    for amount in (0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000):
        print(format_money(amount))
    print(format_money(-1500000))
    print(receipt_line("   Nguyễn Văn An  ", 1005000))
    print(receipt_line("   ", 20000))