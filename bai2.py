shop_name = ""
product_name = ""
product_description = ""
category = ""
keyword_list = []
discount_codes = []

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====")
    print("1. Nhập dữ liệu sản phẩm")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn: ").strip()
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue

    if choice == "1":
        shop_name = input("Nhập tên shop: ")
        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ")
        category = input("Nhập danh mục sản phẩm: ")
        keywords = input("Nhập từ khóa (cách nhau bởi dấu phẩy): ")
        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue
        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue
        clean_shop = shop_name.strip()
        clean_product = product_name.strip().title()
        clean_description = product_description.strip()
        clean_category = category.strip().lower()
        keyword_list = []
        keyword_items = keywords.split(",")
        for keyword in keyword_items:
            clean_keyword = keyword.strip()
            if clean_keyword != "":
                keyword_list.append(clean_keyword)
        print("\n===== THÔNG TIN SẢN PHẨM =====")
        print(f"Tên shop: {clean_shop}")
        print(f"Tên sản phẩm: {clean_product}")
        print(f"Mô tả: {clean_description}")
        print(f"Độ dài mô tả: {len(clean_description)}")
        print(f"Danh mục: {clean_category}")
        print(f"Từ khóa tìm kiếm: {keyword_list}")
        print(f"Số lượng từ khóa: {len(keyword_list)}")
        print(f"Mô tả chữ thường: {clean_description.lower()}")
        print(f"Mô tả chữ hoa: {clean_description.upper()}")

    elif choice == "2":
        if shop_name.strip() == "":
            print("Chưa có dữ liệu shop")
            continue
        new_shop_name = shop_name.strip().lower()
        new_shop_name = new_shop_name.replace(" ", "-")
        if not new_shop_name.startswith("shop-"):
            new_shop_name = "shop-" + new_shop_name
        print("\nTên shop ban đầu:")
        print(shop_name)
        print("Tên shop sau khi chuẩn hóa:")
        print(new_shop_name)

    elif choice == "3":
        discount_code = input("Nhập mã giảm giá: ").strip()
        if discount_code == "":
            print("Mã giảm giá không được rỗng")
        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")
        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")
        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ chứa chữ cái và số")
        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
        else:
            print("Mã giảm giá hợp lệ")
            discount_codes.append(discount_code)
            print("Danh sách mã giảm giá hiện tại:")
            print(discount_codes)

    elif choice == "4":
        if product_description.strip() == "":
            print("Chưa có mô tả sản phẩm")
            continue
        old_word = input("Nhập từ khóa cần tìm: ")
        new_word = input("Nhập từ khóa thay thế: ")
        if old_word in product_description:
            count_word = product_description.count(old_word)
            new_description = product_description.replace(
                old_word,
                new_word
            )
            print(f"\nSố lần xuất hiện: {count_word}")
            print("Mô tả sau khi thay thế:")
            print(new_description)
        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choice == "5":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ")