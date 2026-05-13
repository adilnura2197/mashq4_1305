class Laptop:
    brand = "HP"

    def __init__(self, model, ram, price, battery):
        self.model = model
        self.ram = ram
        self.price = price
        self.battery = battery

    def show_laptop(self):
        print(f"Model: {self.model}")
        print(f"RAM: {self.ram}")
        print(f"Price: {self.price}")
        print(f"Battery: {self.battery}%")

    def charge(self, amount):
        self.battery += amount

    def discount(self, money):
        self.price -= money


l1 = Laptop("Victus", "16GB", 900, 40)
l2 = Laptop("Pavilion", "8GB", 700, 60)

l1.show_laptop()
l2.show_laptop()

l1.charge(30)
l1.discount(100)

l2.charge(20)
l2.discount(50)

l1.show_laptop()
l2.show_laptop()
