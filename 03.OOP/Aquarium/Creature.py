class Creature:
    def __init__(self, name, food_level=0, food_threshold=10, absorption_rate=0.5):
        self.name = name
        self.food_level = food_level
        self.food_threshold = food_threshold
        self.absorption_rate = absorption_rate

    def feed(self, amount):
        if self.food_level < self.food_threshold:
            self.food_level += (amount * self.absorption_rate)
        else:
            print(f"{self.name} doesn't need food.")

    def get_status(self):
        if self.food_level < self.food_threshold:
            print(f"{self.name} needs food.({self.food_level})")
        else:
            print(f"{self.name} doesn't need food.({self.food_level})")
            