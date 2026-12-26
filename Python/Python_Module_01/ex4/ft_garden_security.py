class Plant:
    def __init__(self, n: str, h: float, a: int) -> None:
        self._n = n
        self._h = 0.0
        self._a = 0
        self.set_height(h, False)
        self.set_age(a, False)

    def get_height(self) -> float:
        return self._h

    def set_height(self, height: float, update: bool) -> None:
        if height >= 0:
            self._h = height
            if update:
                print(f"Height updated: {self._h}cm")
        else:
            print(f"{self._n}: Error, height can't be negative")
            print("Height update rejected")

    def get_age(self) -> int:
        return self._a

    def set_age(self, age: int, update: bool) -> None:
        if age >= 0:
            self._a = age
            if update:
                print(f"Age updated: {self._a} days\n")
        else:
            print(f"{self._n}: Error, age can't be negative")
            print("Age update rejected\n")

    def get_name(self) -> str:
        return self._n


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
