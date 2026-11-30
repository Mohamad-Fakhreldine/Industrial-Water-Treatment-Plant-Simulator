from system.treatment_unit import TreatmentUnit
from system.water_profiles import clean_water
from copy import deepcopy

class ReverseOsmosis(TreatmentUnit):

    def __init__(self, name, input_tank, output_tank, water_valve, input_sensor, output_sensor):
        super().__init__(name, input_tank, output_tank, water_valve, input_sensor, output_sensor)
        self.recovery_rate = 75

    def process_water(self, recovery_rate=None, on_update=None, delay=0.05, steps=20):
        treated_water = deepcopy(clean_water)
        super().process_water(
            recovery_rate if recovery_rate is not None else self.recovery_rate,
            on_update=on_update,
            delay=delay,
            steps=steps
        )
        self.output_tank.water = treated_water