# Lớp cha: Nhân vật cơ bản
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


# Lớp con: Chiến binh cận chiến
class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        # Lỗi 1: Quên gọi hàm khởi tạo của lớp cha
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor


# Tạo đối tượng
w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")

# 1: Phân tích lỗi
# Vì sao print(f"Chiến binh {w1.name}...") bị AttributeError?
# -> Vì trong __init__ của Warrior không gọi hàm khởi tạo của lớp Character,
#    nên các thuộc tính name, hp và attack_power không được tạo.
# Lập trình viên đã thiếu cú pháp gì?
# -> Thiếu: super().__init__(name, hp, attack_power)
# Nếu không dùng super().__init__ thì còn cách nào?
# -> Có thể gọi trực tiếp:
#    Character.__init__(self, name, hp, attack_power)
#    Tuy nhiên cách này không được khuyến khích vì kém linh hoạt.
# Nếu đã sửa lỗi trên, chương trình sẽ lỗi gì ở dòng if w1 > w2: ?
# -> TypeError
#    Vì Python không biết cách so sánh hai đối tượng Warrior bằng dấu >.
# Muốn dấu > hoạt động cần khai báo Magic Method nào?
# -> __gt__(self, other)
#    Hàm nhận 2 tham số: self và other.
# 2: Sửa lỗi
class Character:
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.hp = hp
        self.attack_power = attack_power


class Warrior(Character):
    def __init__(self, name, hp, attack_power, bonus_armor):
        super().__init__(name, hp, attack_power)
        self.bonus_armor = bonus_armor

    def get_total_power(self):
        return self.attack_power + self.bonus_armor

    def __gt__(self, other):
        return self.get_total_power() > other.get_total_power()


# Tạo đối tượng
w1 = Warrior("Arthur", 1000, 150, 50)
w2 = Warrior("Lancelot", 900, 180, 10)

print(f"Chiến binh {w1.name} xuất trận!")

if w1 > w2:
    print(f"{w1.name} mạnh hơn {w2.name}!")
else:
    print(f"{w2.name} mạnh hơn hoặc hòa!")