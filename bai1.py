class CoffeeOrder:
    vat_rate = 0.10

    def __init__(self, table_number):
        self.table_number = table_number
        self.__total_amount = 0

    def add_item(self, price):
        if price > 0:
            self.__total_amount += price

    @property
    def total_amount(self):
        return self.__total_amount

    def calculate_final_bill(self):
        return self.__total_amount * (1 + self.vat_rate)

    @classmethod
    def update_vat_rate(cls, new_rate):
        if 0 <= new_rate <= 1:
            cls.vat_rate = new_rate
        else:
            print("Thuế VAT không hợp lệ!")


# ===== KIỂM CHỨNG HỆ THỐNG =====

order_table1 = CoffeeOrder("Bàn 1")
order_table2 = CoffeeOrder("Bàn 2")

# Khách gọi món
order_table1.add_item(50000)
order_table2.add_item(30000)

# Nhân viên gian lận
try:
    order_table1.total_amount = 0
except AttributeError:
    print("Không thể sửa trực tiếp tổng tiền hóa đơn!")

# Quản lý cập nhật VAT xuống 8%
CoffeeOrder.update_vat_rate(0.08)

print(f"Tổng tiền gốc Bàn 1: {order_table1.total_amount} VNĐ")
print(f"Tổng tiền Bàn 1 (sau VAT): {order_table1.calculate_final_bill()} VNĐ")

print(f"Thuế VAT đang áp dụng cho Bàn 1: {order_table1.vat_rate * 100}%")
print(f"Thuế VAT đang áp dụng cho Bàn 2: {order_table2.vat_rate * 100}%")
"""
1. Việc gán trực tiếp order_table1.total_amount = 0 từ bên ngoài đang vi phạm tính chất cốt lõi nào?
=> Vi phạm tính Đóng gói (Encapsulation) vì dữ liệu nội bộ của đối tượng có thể bị truy cập và thay đổi trực tiếp từ bên ngoài.

2. Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, ta cần đổi tên thuộc tính total_amount thành gì để kích hoạt Name Mangling?
=> Đổi thành __total_amount.

3. Sau khi che giấu thuộc tính total_amount, nếu muốn các phần khác của chương trình vẫn có thể xem được tổng tiền (chỉ đọc, không được sửa), ta cần dùng Decorator nào?
=> @property.

4. Tại dòng lệnh self.vat_rate = new_rate trong hàm update_vat_rate, Python thực chất đang làm gì?
=> Python tạo ra một biến instance vat_rate mới cho đối tượng hiện tại, che khuất (shadow) biến class vat_rate.
=> Vì vậy chỉ đối tượng đang gọi hàm thay đổi VAT, các đối tượng khác vẫn dùng VAT cũ.

5. Để phương thức cập nhật thuế có thể thay đổi biến vat_rate cho toàn bộ hóa đơn trong cửa hàng, ta phải dùng Decorator nào và thay self bằng gì?
=> Dùng @classmethod.
=> Thay tham số self bằng cls.
=> Khi đó cập nhật bằng cls.vat_rate = new_rate sẽ làm thay đổi Class Attribute cho tất cả đối tượng.
"""
