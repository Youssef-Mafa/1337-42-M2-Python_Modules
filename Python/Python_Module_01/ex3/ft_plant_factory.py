class Plant:
    def __init__(self, name: str, starting_height: float, starting_age: int) -> None:
        self.name = name
        self.starting_height = starting_height
        self.starting_age = starting_age

    def show(self) -> None:
        n: str = self.name
        h: float = self.starting_height
        a: int = self.starting_age
        print(f"Created: {n}: {round(h, 1)}cm, {a} days old")


def ft_plant_factory() -> None:
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 80.0, 45)
    fern = Plant("Fern", 15.0, 120)
    print("=== Plant Factory Output ===")
    rose.show()
    oak.show()
    cactus.show()
    sunflower.show()
    fern.show()


if __name__ == "__main__":
    ft_plant_factory()
