"""
Rikkei Coffee - Member Card System Refactor
Mục tiêu:
- Encapsulation (__points)
- Data validation qua setter
- Static method utility
- Fix thiết kế OOP sai
"""


# =========================
# (1) CODE REVIEW - PHÂN TÍCH LỖI
# =========================

# Câu 1:
# Nếu points là public:
# - Dữ liệu bị sửa trực tiếp từ bên ngoài
# - Có thể bị gán số âm hoặc string
# - Làm hỏng logic cộng điểm, báo cáo, thống kê


# Câu 2:
# Để kiểm soát gán dữ liệu:
# => dùng @property.setter


# Câu 3:
# self bị dư thừa vì:
# - Hàm không dùng thuộc tính instance nào
# - Chỉ xử lý logic thuần (bill_amount)


# Câu 4:
# => dùng @staticmethod
# Khác @classmethod:
# - staticmethod: không cần self/cls, chỉ là hàm trong class
# - classmethod: có cls, thao tác class attribute


# =========================
# (2) REFACTOR SOURCE CODE
# =========================

class MemberCard:
    """
    Hệ thống thẻ thành viên Rikkei Coffee
    """

    def __init__(self, customer_name: str, points: int = 0):
        self.customer_name = customer_name
        self.__points = 0  # Encapsulation
        self.points = points  # đi qua setter để validate

    # -------- PROPERTY (GETTER) --------
    @property
    def points(self):
        return self.__points

    # -------- SETTER (VALIDATION) --------
    @points.setter
    def points(self, value):
        if isinstance(value, int) and value >= 0:
            self.__points = value
        else:
            print("Dữ liệu điểm không hợp lệ!")

    # -------- BUSINESS LOGIC --------
    def add_points(self, amount: int):
        if isinstance(amount, int) and amount > 0:
            self.__points += amount
        else:
            print("Số điểm cộng không hợp lệ!")

    # -------- STATIC METHOD UTILITY --------
    @staticmethod
    def is_eligible_for_voucher(bill_amount: int) -> bool:
        """
        Kiểm tra hóa đơn có đủ điều kiện nhận voucher không
        (Không phụ thuộc instance)
        """
        return bill_amount >= 200000


# =========================
# TEST CASE
# =========================

card1 = MemberCard("Le Van C", 100)

print("=== BAN ĐẦU ===")
print(f"Khách hàng: {card1.customer_name} | Điểm: {card1.points}")

# Test 1: Gán sai dữ liệu (phải bị chặn)
print("\n=== TEST GÁN SAI ===")
card1.points = -50   # bị từ chối
card1.points = "100" # bị từ chối

print(f"Điểm sau khi gán sai: {card1.points}")

# Test 2: Cộng điểm hợp lệ
card1.add_points(50)
print("\n=== SAU KHI CỘNG ĐIỂM ===")
print(f"Điểm hiện tại: {card1.points}")

# Test 3: Gọi static method trực tiếp từ Class
print("\n=== KIỂM TRA VOUCHER ===")
result = MemberCard.is_eligible_for_voucher(250000)

print(f"Hóa đơn 250k có voucher không? {result}")