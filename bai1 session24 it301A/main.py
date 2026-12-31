from phieu_qua import (
    make_books,
    money,
    check_amount,
    find_pair,
    find_many,
    add_book
)


def show_menu():
    print()
    print("===== FAHASA - DÙNG HẾT PHIẾU QUÀ TẶNG =====")
    print("1. Xem sách")
    print("2. Tìm hai cuốn cho một phiếu")
    print("3. Tìm cho nhiều phiếu")
    print("4. Thêm sách")
    print("5. Thoát")


def show_pair(voucher, pair):
    if pair is None:
        print(
            "Phiếu %s: không có hai cuốn nào vừa đúng"
            % money(voucher)
        )
    else:
        print(
            "Phiếu %s: %s %s + %s %s"
            % (
                money(voucher),
                pair[0][0],
                pair[0][1],
                pair[1][0],
                pair[1][1]
            )
        )


def main():
    books = make_books()
    codes = {book[0] for book in books}

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            for number, book in enumerate(books, start=1):
                print(
                    "%d. %s | %s | %s"
                    % (
                        number,
                        book[0],
                        book[1],
                        money(book[2])
                    )
                )

            print("Có %d cuốn" % len(books))

        elif choice == "2":
            amount_text = input("Nhập giá trị phiếu: ")

            try:
                voucher = check_amount(amount_text)
                pair = find_pair(books, voucher)
                show_pair(voucher, pair)

            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "3":
            vouchers_text = input(
                "Nhập các phiếu, cách nhau bằng dấu chấm phẩy: "
            )

            try:
                results = find_many(books, vouchers_text)

                for voucher, pair in results:
                    show_pair(voucher, pair)

            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "4":
            code = input("Nhập mã sách: ")
            name = input("Nhập tên sách: ")
            price_text = input("Nhập giá sách: ")

            try:
                book = add_book(
                    books,
                    codes,
                    code,
                    name,
                    price_text
                )

                print(
                    "Đã thêm %s | %s | %s"
                    % (
                        book[0],
                        book[1],
                        money(book[2])
                    )
                )

            except ValueError as error:
                print("Lỗi: %s" % error)

        elif choice == "5":
            print(
                "Kho có %d cuốn. Tạm biệt!"
                % len(books)
            )
            break

        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()