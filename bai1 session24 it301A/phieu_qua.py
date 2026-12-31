def make_books():
    return [
        ("FH101", "Dế Mèn phiêu lưu ký", 65000),
        ("FH102", "Tuổi thơ dữ dội", 120000),
        ("FH103", "Số đỏ", 85000),
        ("FH104", "Đất rừng phương Nam", 135000),
        ("FH105", "Truyện Kiều", 85000),
        ("FH106", "Nhật ký trong tù", 50000),
        ("FH107", "Vợ nhặt", 45000),
        ("FH108", "Lão Hạc", 115000)
    ]


def money(value):
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_amount(text):
    t = text.strip().replace(".", "")

    if not t.isdigit() or not 1000 <= int(t) <= 5000000:
        raise ValueError("Số tiền phải là số nguyên từ 1000 đến 5000000")

    return int(t)


def find_pair(books, voucher):
    seen = {}

    for book in books:
        needed_price = voucher - book[2]

        if needed_price in seen:
            return seen[needed_price], book

        if book[2] not in seen:
            seen[book[2]] = book

    return None


def find_many(books, text):
    voucher_texts = [
        part.strip()
        for part in text.split(";")
        if part.strip()
    ]

    if not voucher_texts:
        raise ValueError("Chưa nhập phiếu nào")

    results = []

    for position, voucher_text in enumerate(voucher_texts, start=1):
        try:
            voucher = check_amount(voucher_text)
        except ValueError as error:
            raise ValueError(
                "Phiếu thứ %d: %s" % (position, error)
            )

        pair = find_pair(books, voucher)
        results.append((voucher, pair))

    return results


def add_book(books, codes, code, name, price_text):
    code = code.strip().upper()
    name = name.strip()

    if len(code) != 5 or code[:2] != "FH" or not code[2:].isdigit():
        raise ValueError("Mã sách phải có dạng FH và 3 chữ số")

    if code in codes:
        raise ValueError("Mã sách đã có: %s" % code)

    if not 1 <= len(name) <= 40:
        raise ValueError("Tên sách phải có từ 1 đến 40 ký tự")

    price = check_amount(price_text)

    book = (code, name, price)

    books.append(book)
    codes.add(code)

    return book