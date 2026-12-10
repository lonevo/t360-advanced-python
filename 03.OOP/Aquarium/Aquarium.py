class Aquarium:
    def __init__(self,popilation=0):
        self.creatures = []

    def add(self, creature):
        self.creatures.append(creature)

    def feed_all(self, amount):
        for creature in self.creatures:
            creature.feed(amount/len(self.creatures))
        print("----------Etetés vége----------")

    def get_status(self):
        for creature in self.creatures:
            creature.get_status()

    