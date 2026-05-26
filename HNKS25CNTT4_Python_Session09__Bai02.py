

""" 
    PHÂN TÍCH LỖI:
        Khi chạy dòng này : 
        express_orders.insert(0, "GE100-FAST")
        sẽ thêm phần tử GE100-FAST vào đầu của danh sách
        + vì Dòng này
            express_orders[1] = "GE102-UPDATED" sai 
        + Khi  danh sách ban đàu là ["GE101", "GE102-WRONG", "GE103-CANCEL"]
        sau khi thêm từ GE101 sẽ ở vị trí thứ nhất vòn GE102-Sai được đảy sang chỉ mục thứu 2
        = > Sai về chỉ số đẫn dễn bị lệch giá trị
        + Dòng này : 
            express_orders.pop(3)
        => Dòng này vẫn xóa đúng do người cần xóa sẽ cơ vị trị chỉ mục thứ 3 nhưng nguy cơ tiềm tàng sẽ 
        xóa sai người sẽ khá cao nếu như có nhiều dữ liệu
        + Nếu muốn xóa đúng đơn hàng "GE103-CANCEL" 
        ta nên dùng remove với giá trị là chính cái đơn đó ở bên trong tham số cần xóa
        + Phương thức pop() nếu khoooogn truyền index thì sẽ lấy phần tử ở cuối cùng trong danh sách
        + vì dòng này 
            current_order = express_orders.pop()
        + Nó đang lấy phần tử cuối được được thêm vào lúc trước đó 
        + Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao thì ta cần viết ệnh 
        như sau 
            current_order = express_orders.pop(0)
        Muốn chương trình sửa đúng ta sẽ sửa lại dòng cuối cùng cùng như thay xóa người 
        hủy bằng pop thành remove
        + Cũng như sauwr phần sửa mã đơn hàng luôn
        SỬA CODE
"""
# Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
express_orders.append("GE104")

# Chèn đơn hàng hỏa tốc vào đầu danh sách
express_orders.insert(0, "GE100-FAST")

# Sửa mã đơn hàng bị nhập sai
express_orders[2] = "GE102-UPDATED"

# Xóa đơn hàng bị khách hủy
express_orders.remove("GE103-CANCEL")

# Lấy đơn hàng đầu tiên ra để bắt đầu giao
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)