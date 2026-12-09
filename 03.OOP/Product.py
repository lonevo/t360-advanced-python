class Product:
    name = ""
    price = 0
    quantity = 0
    location = ""

    def __init__(self,name="",price=0.0,quantity=0,location=""):
        self.name = name
        self.price = price
        self.quantity = quantity
        self.location = location

    def apply_discount(self, discount_percentage):
        discount_amount = self.price * (discount_percentage/100)
        self.price -= discount_amount

    def is_in_stock(self):
        return self.quantity > 0

    def restock(self, additional_quantity):
        self.quantity += additional_quantity

    def print(self):
        print(f"Product name: {self.name}")
        print(f"Product price: {self.price}")
        print(f"Product quantity: {self.quantity}")
        print(f"Product location: {self.location}")
        print("-------------------")


white_tea = Product()
white_tea.name = "White Tea"
white_tea.price = 123.5
white_tea.quantity = 50
white_tea.location = "Store A"

white_tea.weight = 0.5 #adding a new attribute "weight" to the Product

print(f"Product name: {white_tea.name}")
print(f"Product price: {white_tea.price}")
print(f"Product quantity: {white_tea.quantity}")
print(f"Product location: {white_tea.location}")
print("-------------------")

black_tea = Product("Black Tea",133.5,5)
black_tea.print()

green_tea = Product("Green Tea",)



