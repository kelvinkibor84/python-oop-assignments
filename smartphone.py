# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def show_specs(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Storage: {self.storage}GB")
        print(f"Battery: {self.battery}mAh")

    def make_call(self, number):
        print(f"Calling {number}... 📞")

    def install_app(self, app_name):
        print(f"Installing {app_name}... 📲")

# Derived class: GamingPhone (demonstrates inheritance)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, cooling_system):
        super().__init__(brand, model, storage, battery)
        self.cooling_system = cooling_system

    # Method overriding (polymorphism)
    def show_specs(self):
        super().show_specs()
        print(f"Cooling System: {self.cooling_system}")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256, 4000)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, 6000, "Advanced Liquid Cooling")

print("Smartphone Specs:")
phone1.show_specs()
print("\nGaming Phone Specs:")
phone2.show_specs()
phone2.make_call("0712345678")
phone2.install_app("PUBG Mobile")
