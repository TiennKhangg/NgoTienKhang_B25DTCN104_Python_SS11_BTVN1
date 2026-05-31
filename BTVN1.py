# Tuple product_info ban đầu có 4 phần tử.
# "SP001" nằm ở index 0.
# product_code = product_info[1] lấy sai mã sản phẩm vì index 1 là tên sản phẩm, không phải mã sản phẩm.
# "Áo polo nam" nằm ở index 1.
# product_name = product_info[2] lấy sai tên sản phẩm vì index 2 là giá bán.
# product_length = product_info.length() gây lỗi vì tuple không có hàm length().
# Muốn đếm số phần tử trong tuple, dùng hàm len().
# product_info[3] = 279000 không hợp lệ vì tuple là kiểu dữ liệu không thể thay đổi (immutable).
# Tuple không cho phép sửa trực tiếp phần tử.
# Muốn cập nhật giá từ 299000 thành 279000, cần tạo tuple mới
product_info = ("SP001", "Áo polo nam", "Size L", 299000)
product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)
product_info = ("SP001", "Áo polo nam", "Size L", 279000)
print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)