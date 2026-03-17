# =======================
# BASE CLASS
# =======================
class Device:
    def __init__(self, name, price, stock, warranty):
        self.name = name
        self.price = price
        self.stock = stock
        self.warranty = warranty

    def display_info(self):
        print(self)

    def __str__(self):
        return f"{self.name} | Price: {self.price} | Stock: {self.stock} | Warranty: {self.warranty} months"

    def apply_discount(self, discount_percentage):
        self.price -= self.price * (discount_percentage / 100)

    def is_available(self, amount):
        return self.stock >= amount

    def reduce_stock(self, amount):
        if self.is_available(amount):
            self.stock -= amount


# =======================
# SMARTPHONE
# =======================
class Smartphone(Device):
    def __init__(self, name, price, stock, warranty, screen_size, battery_life):
        super().__init__(name, price, stock, warranty)
        self.screen_size = screen_size
        self.battery_life = battery_life

    def __str__(self):
        return super().__str__() + f" | Screen: {self.screen_size} | Battery: {self.battery_life}h"

    def make_call(self):
        print(f"{self.name} is making a call")

    def install_app(self):
        print(f"{self.name} is installing an app")


# =======================
# LAPTOP
# =======================
class Laptop(Device):
    def __init__(self, name, price, stock, warranty, ram_size, processor_speed):
        super().__init__(name, price, stock, warranty)
        self.ram_size = ram_size
        self.processor_speed = processor_speed

    def __str__(self):
        return super().__str__() + f" | RAM: {self.ram_size}GB | CPU: {self.processor_speed}GHz"

    def run_program(self):
        print(f"{self.name} is running a program")

    def use_keyboard(self):
        print(f"{self.name} keyboard in use")


# =======================
# TABLET
# =======================
class Tablet(Device):
    def __init__(self, name, price, stock, warranty, screen_resolution, weight):
        super().__init__(name, price, stock, warranty)
        self.screen_resolution = screen_resolution
        self.weight = weight

    def __str__(self):
        return super().__str__() + f" | Resolution: {self.screen_resolution} | Weight: {self.weight}g"

    def browse_internet(self):
        print(f"{self.name} browsing internet")

    def use_touchscreen(self):
        print(f"{self.name} touchscreen in use")


# =======================
# CART
# =======================
class Cart:
    def __init__(self):
        self.items = []
        self.total_price = 0

    def add_device(self, device, amount):
        if device.is_available(amount):
            self.items.append((device, amount))
            self.total_price += device.price * amount
            print("Added to cart")
        else:
            print("Not enough stock")

    def remove_device(self, device, amount):
        for item in self.items:
            if item[0] == device:
                self.items.remove(item)
                self.total_price -= device.price * amount
                print("Removed from cart")
                return

    def get_total_price(self):
        return self.total_price

    def print_items(self):
        print("\nCart:")
        for device, amount in self.items:
            print(f"{device.name} x{amount}")

    def checkout(self):
        for device, amount in self.items:
            if not device.is_available(amount):
                print("Checkout failed")
                return

        for device, amount in self.items:
            device.reduce_stock(amount)

        print("\nPurchase successful!")
        print("Total:", self.total_price)
        self.items.clear()
        self.total_price = 0


# =======================
# SAMPLE DATA (20 devices)
# =======================
devices = [
    Smartphone("iPhone 13", 1000, 10, 12, 6.1, 20),
    Smartphone("Samsung S21", 900, 8, 12, 6.2, 22),
    Smartphone("Xiaomi 12", 700, 15, 12, 6.3, 24),

    Laptop("MacBook Pro", 2000, 5, 24, 16, 3.2),
    Laptop("Dell XPS", 1800, 6, 24, 16, 3.0),
    Laptop("HP Pavilion", 1200, 10, 12, 8, 2.5),

    Tablet("iPad", 800, 12, 12, "2048x1536", 500),
    Tablet("Samsung Tab", 600, 10, 12, "1920x1200", 480),
    Tablet("Lenovo Tab", 400, 20, 12, "1280x800", 450),
]

# добавим до 20 устройств
for i in range(11):
    devices.append(Smartphone(f"Phone{i}", 500+i*10, 10, 12, 6.0, 20))


# =======================
# MENU
# =======================
if __name__ == "__main__":
    cart = Cart()

    while True:
        print("\n1. Show Devices")
        print("2. Show Cart")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            for i, d in enumerate(devices):
                print(f"{i}. {d}")

            idx = int(input("Select device: "))
            amount = int(input("Quantity: "))
            cart.add_device(devices[idx], amount)

        elif choice == "2":
            cart.print_items()
            print("Total:", cart.get_total_price())
            buy = input("Checkout? (y/n): ")
            if buy == "y":
                cart.checkout()

        elif choice == "3":
            break