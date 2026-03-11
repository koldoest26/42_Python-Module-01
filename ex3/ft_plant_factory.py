class Plant:
    def __init__(self, plant, height, days):
        self.plant = plant
        self.height = height
        self.days = days

    def to_string(self):
        print(f"{self.plant} ({self.height}cm, {self.days} days)")


tab_plant = [
    ("Rose", 25, 30),
    ("Oak", 200, 365),
    ("Cactus", 5, 90),
    ("Sunflower", 80, 45),
    ("Fern", 15, 120)
]

nb_plant = 0

print("=== Plant Factory Output ===")
for element in tab_plant:
    plant = Plant(element[0], element[1], element[2])
    print("Created:", end=" ")
    plant.to_string()
    nb_plant += 1
print(f"\nTotal plants created: {nb_plant}")
