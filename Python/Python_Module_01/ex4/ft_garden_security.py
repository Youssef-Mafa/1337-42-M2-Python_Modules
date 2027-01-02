class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.set_height(height, False)
        self.set_age(age, False)

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float, update: bool) -> None:
        if height >= 0:
            self._height = height
            if update:
                print(f"Height updated: {self._height}cm")
        else:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")

    def get_age(self) -> int:
        return self._age

    def set_age(self, age: int, update: bool) -> None:
        if age >= 0:
            self._age = age
            if update:
                print(f"Age updated: {self._age} days\n")
        else:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected\n")

    def get_name(self) -> str:
        return self._name


def ft_garden_security() -> None:
    rose = Plant("Rose", 15.0, 10)
    print("=== Garden Security System ===")
    n = rose.get_name()
    h = rose.get_height()
    a = rose.get_age()
    print(f"Plant created: {n}: {h:.1f}cm, {a} days old\n")

    rose.set_height(25, True)
    rose.set_age(30, True)

    rose.set_height(-25, True)
    rose.set_age(-30, True)

    n = rose.get_name()
    h = rose.get_height()
    a = rose.get_age()
    print(f"Current state: {n}: {h:.1f}cm, {a} days old")


if __name__ == "__main__":
    ft_garden_security()
