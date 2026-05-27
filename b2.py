# Chương trình quản lý danh sách đơn hàng Grab Express bằng List trong Python
# Hệ thống thực hiện thêm, chèn, cập nhật, xóa và lấy đơn hàng ra khỏi danh sách để xử lý giao hàng
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

print("Danh sach đon hang con lai:", express_orders)
print("Đon hang đang giao:", current_order)