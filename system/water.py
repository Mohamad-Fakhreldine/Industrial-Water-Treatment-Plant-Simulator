import math
class Water:
    def __init__(self, temperature, turbidity, suspended_solids, ph, tds, conductivity, hardness, alkalinity, free_chlorine, organic_matter, bacteria_count):
        
        attributes = [
            temperature,
            turbidity,
            suspended_solids,
            ph,
            tds,
            conductivity,
            hardness,
            alkalinity,
            free_chlorine,
            organic_matter,
            bacteria_count
        ]

        if any(isinstance(value, bool) for value in attributes):
            raise TypeError("Boolean values are not allowed.")

        if any(not isinstance(value, (int, float)) for value in attributes):
            raise TypeError("Water measurements must be numeric.")

        if any(not math.isfinite(value) for value in attributes):
            raise ValueError("Water measurements must be finite.")

        if not isinstance(bacteria_count, int):
            raise TypeError("Bacteria count must be an integer.")

        if any(value < 0 for value in attributes):
            raise ValueError("Water measurements cannot be negative.")

        if not 0 <= ph <= 14:
            raise ValueError("PH is not valid.")        

        self.temperature = temperature
        self.turbidity = turbidity
        self.suspended_solids = suspended_solids
        self.ph = ph
        self.tds = tds
        self.conductivity = conductivity
        self.hardness = hardness
        self.alkalinity = alkalinity
        self.free_chlorine = free_chlorine
        self.organic_matter = organic_matter
        self.bacteria_count = bacteria_count

    def has_same_quality(self, other):
        if not isinstance(other, Water):
            return False
        return (
            self.temperature == other.temperature
            and self.turbidity == other.turbidity
            and self.suspended_solids == other.suspended_solids
            and self.ph == other.ph
            and self.tds == other.tds
            and self.conductivity == other.conductivity
            and self.hardness == other.hardness
            and self.alkalinity == other.alkalinity
            and self.free_chlorine == other.free_chlorine
            and self.organic_matter == other.organic_matter
            and self.bacteria_count == other.bacteria_count
        )
