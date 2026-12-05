class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int
    ) -> None:
        self.name = name
        self.growth_per_day = growth_per_day
        self._height = 0.0
        self._age_days = 0
        self.set_height(height)
        self.set_age(age_days)

    def get_height(self) -> float:
        return self._height

    def set_height(self, height: float) -> bool:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            return False
        self._height = height
        return True

    def get_age(self) -> int:
        return self._age_days

    def set_age(self, age_days: int) -> bool:
        if age_days < 0:
            print(f"{self.name}: Error, age can't be negative")
            return False
        self._age_days = age_days
        return True

    def grow(self) -> None:
        self.set_height(self._height + self.growth_per_day)

    def age(self) -> None:
        self._age_days += 1

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._age_days} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 0.8, 10)
    print("Plant created: ", end="")
    rose.show()

    print()
    if rose.set_height(25.0):
        print(f"Height updated: {rose.get_height():g}cm")
    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")

    print()
    if not rose.set_height(-5.0):
        print("Height update rejected")
    if not rose.set_age(-10):
        print("Age update rejected")

    print("\nCurrent state: ", end="")
    rose.show()
