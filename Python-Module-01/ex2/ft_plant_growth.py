class Plant:
    name: str
    height: float
    growth_per_day: float
    age_days: int

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm, {self.age_days} days old")

    def grow(self) -> None:
        self.height += self.growth_per_day

    def age(self) -> None:
        self.age_days += 1


if __name__ == "__main__":
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25
    rose.growth_per_day = 0.8
    rose.age_days = 30
    print("=== Garden Plant Growth ===")
    rose.show()

    start_height = rose.height
    for i in range(1, 8):
        rose.grow()
        rose.age()
        print(f"=== Day {i} ===")
        rose.show()
    print(f"Growth this week: {rose.height - start_height:.1f}cm")
