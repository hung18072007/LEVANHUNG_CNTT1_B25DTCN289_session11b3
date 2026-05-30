""" 
1. Input / Output
Input:
    Lựa chọn chức năng của người dùng (từ 1 đến 5).
    Thông tin nhập từ bàn phím khi thêm/sửa/xóa: Mã sản phẩm, Tên sản phẩm, Giá bán, Số lượng.
Output:
    các thông báo trạng thái thành công/thất bại.
    Danh sách sản phẩm được in định dạng rõ ràng dạng chuỗi ký tự kết hợp biến.
    product_list được cập nhật chính xác sau các thao tác.

2. Đề xuất giải pháp & Xử lý bẫy dữ liệu (Edge Cases)
    Vòng lặp chương trình: Sử dụng vòng lặp while True để giữ chương trình chạy liên tục cho đến khi chọn chức năng 5.
    Chuẩn hóa Mã sản phẩm: Dùng phương thức .strip().upper() để loại bỏ khoảng trắng thừa hai đầu và chuyển thành chữ hoa nhằm tránh lỗi so khớp.
    Kiểm tra trùng/tồn tại mã: Dùng vòng lặp hoặc cú pháp tìm kiếm phần tử trong danh sách để xác định mã sản phẩm đã tồn tại hay chưa.
"""

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n====== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY ======")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    
    match choice:
        case 1:
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                index = 1
                for product in product_list:
                    print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")
                    index += 1
                    
        case 2:
            raw_id = input("Nhập mã sản phẩm: ")
            product_id = raw_id.strip().upper()
            
            is_duplicate = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Mã sản phẩm bị trùng")
                continue
                
            product_name = input("Nhập tên sản phẩm: ").strip()
            price = int(input("Nhập giá bán sản phẩm: "))
            quantity = int(input("Nhập số lượng sản phẩm: "))
            
            if price <= 0 or quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue
                
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }
            product_list.append(new_product)
            print("Thêm sản phẩm thành công")
            
        case 3:
            raw_id = input("Nhập mã sản phẩm cần cập nhật: ")
            product_id = raw_id.strip().upper()
            
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
                    
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần cập nhật!")
                continue
                
            new_name = input(f"Nhập tên mới (Hiện tại: {found_product['product_name']}): ").strip()
            new_price = int(input(f"Nhập giá mới (Hiện tại: {found_product['price']}): "))
            new_quantity = int(input(f"Nhập số lượng mới (Hiện tại: {found_product['quantity']}): "))
            
            if new_price <= 0 or new_quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue
                
            found_product["product_name"] = new_name
            found_product["price"] = new_price
            found_product["quantity"] = new_quantity
            print("Cập nhật thông tin sản phẩm thành công!")
            
        case 4:
            raw_id = input("Nhập mã sản phẩm cần xóa: ")
            product_id = raw_id.strip().upper()
            
            found_product = None
            for product in product_list:
                if product["product_id"] == product_id:
                    found_product = product
                    break
                    
            if found_product is None:
                print("Không tìm thấy mã sản phẩm cần xóa!")
                continue
                
            product_list.remove(found_product)
            print("Xóa sản phẩm thành công!")
            
        case 5:
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")