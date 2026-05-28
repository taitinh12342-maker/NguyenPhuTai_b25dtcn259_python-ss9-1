# Danh sach đon hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")

# Chèn đơn hang hoa toc vao đau danh sách
delivery_orders.insert(0, "GE000")

# Sua ma don hang GE002 thanh GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED" # tại vì 2 câu ở trên đã làm thay đổi index nên cập nhật bị sai

# Xóa đơn hàng bị khách hủy
delivery_orders.remove("GE003-CANCEL") # câu lệnh xóa remove dựa vào giá trị chứ không dựa vào chỉ số

# Lay đon hang cuoi cung ra đe ban giao cho tai xe khac
transferred_order = delivery_orders.pop() # đã thêm biến để lưu vào

print("Danh sach đon hang con lai:", delivery_orders)
print("Đon hang duoc ban giao:", transferred_order)