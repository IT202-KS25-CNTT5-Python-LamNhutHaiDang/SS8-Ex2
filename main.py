shop_name = ""
product_name = ""
description = ""
category = ""
keywords = []
coupon_codes = []


def show_menu():
    print("\n+===================================================+")
    print("|      HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE    |")
    print("+===================================================+")
    print("|   1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê|")
    print("|   2. Chuẩn hóa tên shop                           |")
    print("|   3. Kiểm tra mã giảm giá hợp lệ                  |")
    print("|   4. Tìm kiếm và thay thế từ khóa trong mô tả     |")
    print("|   5. Thoát chương trình                           |")
    print("+===================================================+")


def validate_coupon(coupon):
    coupon = coupon.strip()

    if not coupon:
        return False, "Mã giảm giá không được rỗng"

    if " " in coupon:
        return False, "Mã giảm giá không được chứa khoảng trắng"

    if len(coupon) < 6 or len(coupon) > 12:
        return False, "Độ dài phải từ 6 đến 12 ký tự"

    if coupon != coupon.upper():
        return False, "Mã giảm giá phải viết hoa toàn bộ"

    if not coupon.isalnum():
        return False, "Chỉ được chứa chữ cái và chữ số"

    if not coupon.startswith("SALE"):
        return False, "Mã giảm giá phải bắt đầu bằng SALE"

    return True, ""


while True:

    show_menu()

    choice = input("\nMời bạn chọn chức năng (1-5): ").strip()

    # Bẫy 4
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)

    # Bẫy 3
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ!")
        continue

    # CHỨC NĂNG 1
    if choice == 1:

        print("\n===== NHẬP THÔNG TIN SẢN PHẨM =====")

        temp_shop = input("Tên shop: ")

        # Bẫy 1
        if not temp_shop.strip():
            print("Tên shop không được bỏ trống")
            continue

        temp_product = input("Tên sản phẩm: ")

        temp_description = input("Mô tả sản phẩm: ")

        # Bẫy 2
        if not temp_description.strip():
            print("Mô tả sản phẩm không được rỗng")
            continue

        temp_category = input("Danh mục sản phẩm: ")

        keyword_input = input(
            "Danh sách từ khóa (cách nhau bởi dấu phẩy): "
        )

        # Chuẩn hóa
        shop_name = temp_shop.strip()

        product_name = temp_product.strip().title()

        description = temp_description.strip()

        category = temp_category.strip().lower()

        keywords = [
            keyword.strip()
            for keyword in keyword_input.split(",")
            if keyword.strip()
        ]

        print("\n===== BÁO CÁO THỐNG KÊ =====")

        print(f"Tên shop: {shop_name}")
        print(f"Tên sản phẩm: {product_name}")
        print(f"Mô tả sản phẩm: {description}")

        print(f"Độ dài mô tả: {len(description)} ký tự")

        print(f"Danh mục: {category}")

        print(f"Danh sách từ khóa: {keywords}")

        print(f"Số lượng từ khóa: {len(keywords)}")

        print("\nMô tả chữ thường:")
        print(description.lower())

        print("\nMô tả chữ hoa:")
        print(description.upper())

    # CHỨC NĂNG 2
    elif choice == 2:

        if not shop_name:
            print("Vui lòng nhập thông tin sản phẩm trước!")
            continue

        normalized_shop = shop_name.strip().lower()

        normalized_shop = "-".join(
            normalized_shop.split()
        )

        if not normalized_shop.startswith("shop-"):
            normalized_shop = "shop-" + normalized_shop

        print("\n===== CHUẨN HÓA TÊN SHOP =====")
        print(f"Tên shop ban đầu : {shop_name}")
        print(f"Tên shop chuẩn hóa: {normalized_shop}")

    # CHỨC NĂNG 3
    elif choice == 3:

        coupon = input("Nhập mã giảm giá: ")

        valid, message = validate_coupon(coupon)

        if valid:

            coupon_codes.append(coupon.strip())

            print("\nMã giảm giá hợp lệ")

            print("Danh sách mã giảm giá:")

            for code in coupon_codes:
                print("-", code)

        else:

            print("\nMã giảm giá không hợp lệ:")
            print(message)

    # CHỨC NĂNG 4
    elif choice == 4:

        if not description:
            print("Vui lòng nhập thông tin sản phẩm trước!")
            continue

        keyword = input("Từ khóa cần tìm: ").strip()

        replacement = input(
            "Từ khóa thay thế: "
        ).strip()

        count = description.count(keyword)

        if count > 0:

            description = description.replace(
                keyword,
                replacement
            )

            print(f"\nSố lần xuất hiện của từ khóa: {count}")

            print("\nMô tả sau khi thay thế:")
            print(description)

        else:

            print("\nKhông tìm thấy từ khóa trong mô tả sản phẩm.")

    # CHỨC NĂNG 5
    elif choice == 5:

        print("\nThoát chương trình")
        break