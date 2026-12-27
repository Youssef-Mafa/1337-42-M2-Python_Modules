class Plant:
    class Stats:
        def __init__(self) -> None:
            self._n_grow: int = 0
            self._n_age: int = 0
            self._n_show: int = 0

        def add_grow(self) -> None:
            self._n_grow += 1

        def add_age(self) -> None:
            self._n_age += 1

        def add_show(self) -> None:
            self._n_show += 1

        def show_stats(self) -> None:
            print(
                f"Stats: {self._n_grow} grow, {self._n_age}"
                f" age, {self._n_show} show"
            )

    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = height if height >= 0 else 0.0
        self._age = age if age >= 0 else 0
        self._stats = self.Stats()

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show_stats(self) -> None:
        self._stats.show_stats()

    def show(self) -> None:
        self._stats.add_show()
        print(
            f"{self._name}: {round(self._height, 1)}cm, {self._age} days old"
        )

    def grow(self, growth: float) -> None:
        self._stats.add_grow()
        self._height += growth

    def age(self, days: int) -> None:
        self._stats.add_age()
        self._age += days

    @staticmethod
    def check_age(days: int) -> bool:
        return days > 365

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.is_bloom: bool = False

    def bloom(self) -> None:
        self.is_bloom = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_bloom:
            print(f" {self.get_name()} is blooming beautifully!")
        else:
            print(f" {self.get_name()} has not bloomed yet")


class Seed(Flower):
    def __init__(
        self, name: str,
        height: float,
        age: int,
        color: str
    ) -> None:
        super().__init__(name, height, age, color)
        self.seeds = 0

    def set_seeds(self, n_seeds: int) -> None:
        if n_seeds > 0:
            self.seeds = n_seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


class Tree(Plant):
    def __init__(
        self, name: str, height: float, age: int, trunk_diameter: float
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._n_shade = 0

    def produce_shade(self) -> None:
        self._n_shade += 1
        print(f"[asking the {self.get_name()} to produce shade]")
        print(
            f"Tree {self.get_name()} now produces a shade of"
            f" {round(self.get_height(), 1)}cm long and"
            f" {round(self.trunk_diameter, 1)}cm wide."
        )

    def show_stats(self) -> None:
        super().show_stats()
        print(f" {self._n_shade} shade")

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")


def display_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.show_stats()


def ft_garden_analytics() -> None:
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print()
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stats(rose)
    print(f"[asking the {rose.get_name()} to grow and bloom]")
    rose.bloom()
    rose.grow(8.0)
    rose.show()
    display_stats(rose)
    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stats(oak)
    oak.produce_shade()
    display_stats(oak)
    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print(f"[make {sunflower.get_name()} grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.set_seeds(42)
    sunflower.show()
    display_stats(sunflower)
    print()
    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    display_stats(unknown)


if __name__ == "__main__":
    ft_garden_analytics()
