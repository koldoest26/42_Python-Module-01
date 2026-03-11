class Plant:
    """Base class for the plant hierarchy."""
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

    def grow(self, amount: int) -> None:
        self.height += amount
        print(f"{self.name} grew {amount}cm")

    def get_score(self) -> int:
        # Base score is just the height
        return self.height

    def __str__(self) -> str:
        return f"- {self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """Derived from Plant, adds color."""
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)
        self.color = color

    def get_score(self) -> int:
        # Calls Plant's get_score (height), and adds 15 points for blooming
        return super().get_score() + 15

    def __str__(self) -> str:
        return (f"- {self.name}: {self.height}cm, "
                f"{self.color} flowers (blooming)")


class PrizeFlower(FloweringPlant):
    """Derived from FloweringPlant, adds prize points."""
    def __init__(
        self, name: str, height: int, color: str, points: int
    ) -> None:
        super().__init__(name, height, color)
        self.points = points

    def get_score(self) -> int:
        # Calls FloweringPlant's get_score (height + 15), and adds prize points
        return super().get_score() + self.points

    def __str__(self) -> str:
        return (f"- {self.name}: {self.height}cm, "
                f"{self.color} flowers (blooming), "
                f"Prize points: {self.points}")


class GardenManager:
    """Manager for multiple gardens."""
    # Class variable to track total gardens created
    total_gardens = 0

    def __init__(self, name: str) -> None:
        self.name = name
        self.plants = []
        self.total_growth = 0
        GardenManager.total_gardens += 1

    class GardenStats:
        """Nested helper class for statistics."""
        @staticmethod
        def get_counts(plants: list) -> tuple:
            # type() is used to count exact types, not subclasses
            reg, flow, prize = 0, 0, 0
            for p in plants:
                if type(p) is Plant:
                    reg += 1
                elif type(p) is FloweringPlant:
                    flow += 1
                elif type(p) is PrizeFlower:
                    prize += 1
            return reg, flow, prize

        @staticmethod
        def get_total_score(plants: list) -> int:
            return sum(p.get_score() for p in plants)

    def add_plant(self, plant: Plant, silent: bool = False) -> None:
        self.plants.append(plant)
        if not silent:
            print(f"Added {plant.name} to {self.name}'s garden")

    def grow_all(self, amount: int) -> None:
        print(f"{self.name} is helping all plants grow...")
        for plant in self.plants:
            plant.grow(amount)
            self.total_growth += amount

    @staticmethod
    def validate_height(height: int) -> bool:
        return height > 0

    @classmethod
    def create_garden_network(cls):
        bob = cls("Bob")
        bob.add_plant(Plant("Bonsai", 92), silent=True)
        return bob

    def generate_report(self, other_garden) -> None:
        print(f"=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for p in self.plants:
            print(p)

        stats = self.GardenStats
        reg, flow, prize = stats.get_counts(self.plants)

        print(f"Plants added: {len(self.plants)}, "
              f"Total growth: {self.total_growth}cm")
        print(f"Plant types: {reg} regular, {flow} flowering, "
              f"{prize} prize flowers")

        is_valid = self.validate_height(self.plants[0].height)
        print(f"Height validation test: {is_valid}")

        my_score = stats.get_total_score(self.plants)
        their_score = stats.get_total_score(other_garden.plants)

        print(f"Garden scores - {self.name}: {my_score}, "
              f"{other_garden.name}: {their_score}")
        print(f"Total gardens managed: {GardenManager.total_gardens}")


def main() -> None:
    print("=== Garden Management System Demo ===")

    alice_garden = GardenManager("Alice")

    alice_garden.add_plant(Plant("Oak Tree", 100))
    alice_garden.add_plant(FloweringPlant("Rose", 25, "red"))
    alice_garden.add_plant(PrizeFlower("Sunflower", 50, "yellow", 10))

    alice_garden.grow_all(1)

    bob_garden = GardenManager.create_garden_network()

    alice_garden.generate_report(bob_garden)


if __name__ == "__main__":
    main()
