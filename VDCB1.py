# dữ liệu đầu vào 
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# thêm đơn hàng vào cuối 
delivery_orders.append("GE004")

# chèn đơn hỏa tốc vào đầu
delivery_orders.insert(0, "GE000")

# sửa mã thành update
delivery_orders[2] = "GE002-UPDATED"

# hủy đơh hàng
delivery_orders.remove("GE003-CANCEL")

# pop() bốc đơn cuối ra, nhớ gán vào biến để lưu lại k mất
transferred_order = delivery_orders.pop()

# in kết quả kiểm tra 
print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)