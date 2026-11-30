
class WaterQualitySensor:
    def __init__(self, name):
        self.name = name
        self.last_readings = None

    def inspect(self, water):
        if water is None:
            raise ValueError("Cannot inspect missing water.")
        self.last_readings = vars(water).copy()
        print(f"\n--- {self.name} ---")
        for attribute, value in self.last_readings.items():
            print(f"{attribute}: {value}")