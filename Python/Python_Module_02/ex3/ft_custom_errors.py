class GardenError(Exception):
    def __init__(self, message: str = "Unknown Garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown Plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown Water error") -> None:
        super().__init__(message)


def plant_health(name: str, healthy: bool) -> None:
    if healthy:
        print(f"The {name} plant is healthy!")
    else:
        raise PlantError(f"The {name} plant is wilting!")


def water_tank(liter: int) -> None:
    if liter >= 5:
        print("There is enough water in the tank!")
    else:
        raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===")
    print()
    print("Testing PlantError...")
    try:
        plant_health("tomato", False)
    except PlantError as err:
        print(f"Caught PlantError: {err}")
    print()
    print("Testing WaterError...")
    try:
        water_tank(3)
    except WaterError as err:
        print(f"Caught WaterError: {err}")
    print()
    print("Testing catching all garden errors...")
    try:
        plant_health("tomato", False)
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    try:
        water_tank(3)
    except GardenError as err:
        print(f"Caught GardenError: {err}")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
