class Plant:
    class Stats:
        def __init__(self) -> None:
            self._grow_count = 0
            self._age_count = 0
            self._show_count = 0

        def record_grow(self) -> None:
            self._grow_count += 1

        def record_age(self) -> None:
            self._age_count += 1

        def record_show(self) -> None:
            self._show_count += 1

        def show(self) -> None:
            print(
                f"Stats: {self._grow_count} "
                f"grow, {self._age_count} "
                f"age, {self._show_count} show"
            )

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
        self._stats = Plant.Stats()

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
        self._stats.record_grow()
        self.set_height(self._height + self.growth_per_day)

    def age(self, days: int = 1) -> None:
        self._stats.record_age()
        self.set_age(self._age_days + days)

    def show(self) -> None:
        self._stats.record_show()
        print(f"{self.name}: {self._height:.1f}cm, {self._age_days} days old")

    def show_stats(self) -> None:
        self._stats.show()

    @staticmethod
    def is_older_than_year(age_days: int) -> bool:
        return age_days > 365

    @classmethod
    def anonymous(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0.0, 0)


class Flower(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int,
        color: str,
    ) -> None:
        super().__init__(name, height, growth_per_day, age_days)
        self.color = color
        self.is_blooming: bool = False

    def bloom(self) -> None:
        self.is_blooming = True

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if self.is_blooming:
            print(f" {self.name} is blooming beautifully!")
        else:
            print(f" {self.name} has not bloomed yet")


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int,
        trunk_diameter: float
    ) -> None:
        super().__init__(name, height, growth_per_day, age_days)
        self.trunk_diameter = trunk_diameter
        self._shade_count = 0

    def record_shade(self) -> None:
        self._shade_count += 1

    def produce_shade(self) -> None:
        self.record_shade()
        print(
            f"Tree {self.name} now produces a shade of "
            f"{self.get_height():.1f}cm long and "
            f"{self.trunk_diameter:.1f}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter}cm")

    def show_stats(self) -> None:
        super().show_stats()
        print(f" {self._shade_count} shade")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int,
        harvest_season: str,
    ) -> None:
        super().__init__(name, height, growth_per_day, age_days)
        self.harvest_season = harvest_season
        self.nutritional_value: float = 0.0

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 0.5

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += 0.5

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value:g}")


class Seed(Flower):
    def __init__(
        self,
        name: str,
        height: float,
        growth_per_day: float,
        age_days: int,
        color: str,
        seeds: int
    ) -> None:
        super().__init__(name, height, growth_per_day, age_days, color)
        self._seeds_after_bloom = seeds
        self.seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self.seeds = self._seeds_after_bloom

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")


def print_stats(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.show_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    for age_days in (30, 400):
        older = Plant.is_older_than_year(age_days)
        print(f"Is {age_days} days more than a year? -> {older}")

    print("\n=== Flower")
    rose = Flower("Rose", 15.0, 8.0, 10, "red")
    rose.show()
    print_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    print_stats(rose)

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 0.3, 365, 5.0)
    oak.show()
    print_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print_stats(oak)

    print("\n=== Seed")
    sunflower = Seed("Sunflower", 80.0, 30.0, 45, "yellow", 42)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    print_stats(sunflower)

    print("\n=== Anonymous")
    unknown = Plant.anonymous()
    unknown.show()
    print_stats(unknown)
