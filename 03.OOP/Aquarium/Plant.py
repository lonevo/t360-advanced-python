class Plant:
    def __init__(self, name, food_level=0):
        self.name = name
        self.food_level = food_level

    def feed(self, amount):
        if self.food_level < 15:
            self.food_level += (amount*0.5)
        else:
            print(f"{self.name} doesn't need food.")

    def get_status(self):
            if self.food_level < 15:
                print(f"{self.name} needs food.({self.food_level})")
            else:
                print(f"{self.name} doesn't need food.({self.food_level})")

                