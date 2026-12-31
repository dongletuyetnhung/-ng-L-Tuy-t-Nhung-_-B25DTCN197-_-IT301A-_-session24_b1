Phân tích và thiết kế: ghép sách dùng hết phiếu quà tặng Fahasa
1. Input / Output
        Chức năng	Dữ liệu nhập	Kết quả khi hợp lệ	Trường hợp lỗi
        make_books()	Không có	Danh sách 8 sách dạng (mã, tên, giá) theo thứ tự nhập kho	Không có
        money(value)	Số nguyên tiền	Chuỗi có dấu chấm phân cách hàng nghìn và đ	Không có
        check_amount(text)	Chuỗi tiền, cho phép dấu chấm	Số nguyên từ 1.000 đến 5.000.000	Số tiền phải là số nguyên từ 1000 đến 5000000
        find_pair(books, voucher)	Danh sách sách và giá trị phiếu	Cặp hai cuốn khác nhau có tổng giá đúng bằng phiếu, hoặc None	Không có cặp thì trả None
        find_many(books, text)	Chuỗi nhiều phiếu, phân cách bằng ;	Danh sách (giá trị phiếu, cặp sách hoặc None) theo thứ tự nhập	Chưa nhập phiếu nào; hoặc Phiếu thứ k: ...
        add_book(...)	Danh sách, tập mã, mã, tên, giá	Bộ (mã, tên, giá) và cập nhật kho/tập mã	Mã sai/trùng, tên sai hoặc giá sai
        main()	Lựa chọn menu và dữ liệu người dùng nhập	In kết quả tương ứng, tiếp tục chạy đến khi chọn 5	In Lỗi: ..., không làm dừng chương trình
2. Luồng chương trình
        1. Khởi tạo danh sách sách bằng make_books().
        2. Tạo tập codes chứa các mã sách đang có.
        3. Hiển thị menu và nhận lựa chọn.
        4. Nếu chọn 1: duyệt danh sách, in từng sách và tổng số sách.
        5. Nếu chọn 2: kiểm tra giá trị phiếu, gọi find_pair(), sau đó in kết quả.
        6. Nếu chọn 3: gọi find_many() để kiểm tra toàn bộ danh sách phiếu trước; chỉ khi hợp lệ mới in các kết quả.
        7. Nếu chọn 4: gọi add_book(); chỉ thêm sau khi tất cả dữ liệu hợp lệ.
        8. Nếu chọn 5: in số sách hiện có và kết thúc.
        9. Lựa chọn khác: thông báo không hợp lệ và quay lại menu.
3. Các bước và lưu đồ của find_pair; chạy tay phiếu 200.000đ
Các bước thuật toán
        1. Tạo từ điển seen, ban đầu rỗng. Khóa là giá sách, giá trị là cuốn sách đầu tiên đã gặp có giá đó.
        2. Duyệt lần lượt từng cuốn theo thứ tự nhập kho.
        3. Với cuốn hiện tại, tính needed_price = voucher - book[2].
        4. Tra needed_price trong seen.
        5. Nếu đã có, trả về (seen[needed_price], book).
        6. Nếu chưa có, lưu cuốn hiện tại vào seen nếu mức giá này chưa xuất hiện.
        7. Duyệt hết mà không tìm được thì trả về None.
        Lưu đồ dạng chữ
        Bắt đầu
        |
        Tạo từ điển seen rỗng
        |
        Còn cuốn sách tiếp theo?
        | Không
        v
        Trả về None
        ^
        |
        Có
        |
        Lấy giá cần tìm = phiếu - giá sách hiện tại
        |
        Giá cần tìm có trong seen?
        | Có                 | Không
        v                    v
        Trả về cặp sách     Giá hiện tại đã có trong seen?
                                | Chưa
                                v
                        Lưu cuốn hiện tại
                                |
                        Xét cuốn tiếp theo
        Bảng chạy tay với phiếu 200.000đ
        Cuốn đang xét	Giá cần tìm	Đã có trong từ điển?	Từ điển sau bước
        FH101 – Dế Mèn phiêu lưu ký (65.000)	135.000	Chưa	{65.000: FH101}
        FH102 – Tuổi thơ dữ dội (120.000)	80.000	Chưa	{65.000: FH101, 120.000: FH102}
        FH103 – Số đỏ (85.000)	115.000	Chưa	{65.000: FH101, 120.000: FH102, 85.000: FH103}
        FH104 – Đất rừng phương Nam (135.000)	65.000	Có, FH101	Tìm thấy cặp FH101 + FH104 và kết thúc
        Kết quả: FH101 Dế Mèn phiêu lưu ký + FH104 Đất rừng phương Nam.
4. Tra trước, ghi sau; hai cuốn cùng giá
        Phải tra giá còn thiếu trước khi thêm cuốn hiện tại vào từ điển. Nếu thêm trước rồi mới tra, một cuốn có thể tự ghép với chính nó. Ví dụ phiếu 240.000đ và chỉ có một cuốn FH102 giá 120.000đ: nếu thêm giá 120.000đ trước, khi tra giá còn thiếu 120.000đ sẽ tìm thấy chính FH102 và tạo ra kết quả sai.

        Với hai cuốn khác nhau cùng giá 85.000đ, phiếu 170.000đ vẫn hợp lệ. Khi xét FH103, từ điển chưa có 85.000đ nên lưu FH103. Khi xét FH105, giá còn thiếu 85.000đ đã có FH103, do đó trả về (FH103, FH105).
5. Số cặp của vét cạn và Big-O
        Với n cuốn sách, vét cạn kiểm tra từng cặp khác nhau:

        n * (n - 1) / 2
        - Với 8 cuốn: 8 * 7 / 2 = 28 cặp.
        - Với 200.000 cuốn: 200.000 * 199.999 / 2 = 19.999.900.000 cặp.
        Độ phức tạp
        Cách làm	Thời gian	Bộ nhớ phụ
        Vét cạn hai vòng lặp	O(n²)	O(1)
        Dùng từ điển trong find_pair	Trung bình O(n)	O(n)
        find_pair chỉ duyệt danh sách một lượt. Mỗi cuốn thực hiện phép tra cứu và thêm vào từ điển với thời gian trung bình O(1). Danh sách sách ban đầu không bị sắp xếp hoặc thay đổi.