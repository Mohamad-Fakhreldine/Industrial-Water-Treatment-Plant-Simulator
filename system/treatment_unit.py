from system.water_tank import WaterTank
from system.water_valve import WaterValve
from system.water_sensor import WaterQualitySensor
import time

class TreatmentUnit:
    def __init__(
        self,
        name,
        input_tank,
        output_tank,
        water_valve,
        input_sensor,
        output_sensor
    ):
        if not isinstance(input_tank, WaterTank) or not isinstance(output_tank, WaterTank):
            raise TypeError("Tanks must be a WaterTank object.")
        if not isinstance(water_valve, WaterValve):
            raise TypeError("water_valve must be a WaterValve object.")
        if not isinstance(input_sensor, WaterQualitySensor) or not isinstance(output_sensor, WaterQualitySensor):
            raise TypeError("Sensors must be a WaterQualitySensor object.")

        self.name = name
        self.input_tank = input_tank
        self.output_tank = output_tank
        self.water_valve = water_valve
        self.max_processing_capacity = 1000
        self.min_operating_volume = 500
        self.exhaustion = 0
        self.exhaustion_limit = 95
        self.cleaning_threshold = 80
        self.exhaustion_factor = 100
        self.total_processed = 0
        self.input_sensor = input_sensor
        self.output_sensor = output_sensor
        self.is_running = False

    def start_operation(self):
        if self.is_running:
            raise RuntimeError("The treatment unit is already running.")
        elif self.input_tank.current_volume < self.min_operating_volume:
            raise ValueError("Not enough water in the first chamber.")
        elif self.input_tank.current_volume > self.max_processing_capacity:
            raise ValueError("Water exceeds processing limit.")

        batch_exhaustion = (
            self.input_tank.current_volume / self.exhaustion_factor
        )

        if self.exhaustion + batch_exhaustion > self.exhaustion_limit:
            raise RuntimeError("Treatment unit is exhausted.")

        self.input_sensor.inspect(self.input_tank.water)
        self.water_valve.open_valve()
        self.is_running = True

    def process_water(
        self,
        recovery_rate,
        on_update=None,
        delay=0.05,
        steps=20
    ):
        if not self.is_running:
            raise RuntimeError("The machine is not running.")
        elif isinstance(recovery_rate, bool) or not isinstance(recovery_rate, (int, float)) or not 0 <= recovery_rate <= 100:
            raise ValueError("The recovery rate is abnormal.")
        elif self.input_tank.current_volume < self.min_operating_volume:
            raise ValueError("Not enough water in the first chamber.")
        elif self.output_tank.current_volume > 0:
            raise RuntimeError("Empty the output chamber before starting another operation.")

        input_volume = self.input_tank.current_volume
        output_volume = input_volume * (recovery_rate / 100)

        self.exhaustion += input_volume / self.exhaustion_factor
        self.total_processed += input_volume

        if on_update is None:
            self.output_tank.current_volume = output_volume
            self.input_tank.current_volume = 0
            return

        for step in range(1, steps + 1):
            fraction = step / steps

            self.input_tank.current_volume = input_volume * (1 - fraction)
            self.output_tank.current_volume = output_volume * fraction

            if step == steps:
                self.input_tank.current_volume = 0

            on_update()

            if delay > 0 and step < steps:
                time.sleep(delay)

    def stop_operation(self):
        if not self.is_running:
            raise RuntimeError("The treatment unit is not running.")

        self.water_valve.close_valve()
        self.is_running = False
        self.output_sensor.inspect(self.output_tank.water)

    def clean_filters(self):
        if self.is_running:
            raise RuntimeError("Stop the machine before cleaning.")
        if self.exhaustion < self.cleaning_threshold:
            raise RuntimeError("The filter doesn't need cleaning.")

        self.exhaustion = 0

    def needs_cleaning(self):
        batch_exhaustion = (
            self.input_tank.current_volume / self.exhaustion_factor
        )

        return (
            self.exhaustion + batch_exhaustion > self.exhaustion_limit
            or self.exhaustion >= self.cleaning_threshold
        )
 