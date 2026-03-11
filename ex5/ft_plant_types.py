class Plant:

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    # Derived from plant
    def __init__(
        self, name: str, height: int, age: int, color: str
    ) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(
        self, name: str, height: int, age: int, trunk_diameter: int
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        shade = (self.trunk_diameter * 39) // 25
        print(f"{self.name} provides {shade} square meters of shade")


class Vegetable(Plant):

    def __init__(
        self, name: str, height: int, age: int,
        harvest_season: str, nutritional_value: str
    ) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


def main() -> None:
    print("=== Garden Plant Types ===")

    flowers = [
        Flower("Rose", 25, 30, "red"),
        Flower("Tulip", 15, 20, "yellow")
    ]

    trees = [
        Tree("Oak", 500, 1825, 50),
        Tree("Pine", 800, 3650, 40)
    ]

    vegetables = [
        Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Carrot", 15, 60, "autumn", "vitamin A")
    ]

    rose = flowers[0]
    oak = trees[0]
    tomato = vegetables[0]

    print(
        f"{rose.name} (Flower): {rose.height}cm, "
        f"{rose.age} days, {rose.color} color"
    )
    rose.bloom()

    print(
        f"{oak.name} (Tree): {oak.height}cm, {oak.age} days, "
        f"{oak.trunk_diameter}cm diameter"
    )
    oak.produce_shade()

    print(
        f"{tomato.name} (Vegetable): {tomato.height}cm, "
        f"{tomato.age} days, {tomato.harvest_season} harvest"
    )
    print(f"{tomato.name} is rich in {tomato.nutritional_value}")


if __name__ == "__main__":
    main()
