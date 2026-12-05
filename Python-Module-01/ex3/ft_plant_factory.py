class Plant:
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int
    ) -> None:
        self.name = name
        self.height = height
        self.growth_per_day = growth_per_day
        self.age_days = age_days

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")

    def grow(self) -> None:
        self.height += self.growth_per_day

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    plants = [
        Plant("Rose", 25.0, 0.8, 30),
        Plant("Oak", 200.0, 0.3, 365),
        Plant("Cactus", 5.0, 0.1, 90),
        Plant("Sunflower", 80.0, 1.5, 45),
        Plant("Fern", 15.0, 0.4, 120),
    ]
    for plant in plants:
        print("Created: ", end="")
        plant.show()
