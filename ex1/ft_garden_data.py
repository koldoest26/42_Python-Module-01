class Plant:
    def __init__(self, plant, height, days):
        self.plant = plant
        self.height = height
        self.days = days

    def to_string(self):
        print(f"{self.plant}: {self.height}cm, {self.days} days old")


def main():
    plant1 = Plant("Rose", 25, 30)
    plant2 = Plant("Sunflower", 80, 45)
    plant3 = Plant("Cactus", 15, 120)
    print("=== Garden Plant Registry ===")
    plant1.to_string()
    plant2.to_string()
    plant3.to_string()


main()
