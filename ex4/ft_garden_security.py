class SecurePlant:

    def __init__(self, name: str, height: int = 0, age: int = 0) -> None:
        self.name = name
        self.__height = height if height >= 0 else 0
        self.__age = age if age >= 0 else 0
        print(f"Plant created: {self.name}")

    def set_height(self, value: int) -> None:
        if value < 0:
            print(f"Invalid operation attempted: height {value}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = value
            print(f"Height updated: {self.get_height()}cm [OK]")

    def set_age(self, value: int) -> None:
        if value < 0:
            print(f"Invalid operation attempted: age {value} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__age = value
            print(f"Age updated: {self.get_age()} days [OK]")

    def get_age(self) -> int:
        return self.__age

    def get_height(self) -> int:
        return self.__height


def main() -> None:
    print("=== Garden Security System ===")
    rose = SecurePlant("Rose")
    rose.set_height(25)
    rose.set_age(30)
    rose.set_height(-5)

    print(
        f"Current plant: {rose.name} "
        f"({rose.get_height()}cm, {rose.get_age()} days)"
    )


if __name__ == "__main__":
    main()
