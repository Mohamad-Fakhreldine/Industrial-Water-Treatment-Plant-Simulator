from system.water import Water
import math
class WaterTank:
    def __init__(self, name, capacity, current_volume, water=None):
        if water is not None and not isinstance(water, Water):
            raise TypeError("Water must be a Water object.")
        if not isinstance(capacity, (int, float)) or not isinstance(current_volume, (int, float)) or isinstance(capacity, bool) or isinstance(current_volume, bool):
            raise TypeError("Wrong Data type used.")
        elif (
    not math.isfinite(capacity)
    or not math.isfinite(current_volume) or current_volume > capacity or current_volume < 0 or capacity <= 0):
            raise ValueError("Invalid value used.")
        else:
            self.name = name
            self.capacity = capacity
            self.current_volume = current_volume
            self.water = water

    def add_water(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Invalid amount to add datatype entered.")
        elif not math.isfinite(amount) or amount <= 0 or (self.current_volume + amount) > self.capacity:
            raise ValueError("Invalid amount to add entered.")
        else:
            self.current_volume = self.current_volume + amount
            print("Operation Successful!")
            self.status()

    def remove_water(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise TypeError("Invalid amount to remove datatype entered.")
        elif not math.isfinite(amount) or amount <= 0 or (self.current_volume - amount) < 0:
            raise ValueError("Invalid amount to remove entered.")
        else:
            self.current_volume = self.current_volume - amount
            print("Operation Successful!")
            self.status()

    def status(self):
        print("STATUS REPORT")
        print(f"Tank name: {self.name}")
        print(f"Total Capacity: {self.capacity}")
        print(f"Current Volume: {self.current_volume}")
        print(f"Current Percetage Filled: {self.get_fill_percentage()}")

    def get_fill_percentage(self):
        percentage = (self.current_volume/self.capacity) * 100
        return percentage