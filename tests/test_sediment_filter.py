import unittest
from unittest.mock import patch
from system.sediment_filter import SedimentFilter
from system.water_tank import WaterTank
from system.water_valve import WaterValve
from system.water_sensor import WaterQualitySensor
from system.water_profiles import raw_water, sediment_free_water
from copy import deepcopy

class TestSedimentFilter(unittest.TestCase):

    def setUp(self):
        self.input_tank = WaterTank("Input Tank", 50000, 1000)
        self.output_tank = WaterTank("Output Tank", 50000, 0)
        self.water_valve = WaterValve("Water valve")
        self.input_sensor = WaterQualitySensor("Input sensor")
        self.output_sensor = WaterQualitySensor("Output sensor")
        self.input_tank.water = deepcopy(raw_water)
        self.machine = SedimentFilter(
            "Sediment filter",
            self.input_tank,
            self.output_tank,
            self.water_valve,
            self.input_sensor,
            self.output_sensor
        )

    def test_recovery_rate(self):
        self.assertEqual(self.machine.recovery_rate, 98)

    def test_using_recovery_rate(self):
        self.machine.input_tank.current_volume = 1000
        self.machine.output_tank.current_volume = 0
        self.machine.exhaustion = 0
        self.machine.start_operation()
        self.machine.process_water()
        self.assertEqual(self.machine.output_tank.current_volume, 980)

    def test_using_invalid_recovery_rate(self):
        self.machine.input_tank.current_volume = 1000
        self.machine.output_tank.current_volume = 0
        self.machine.exhaustion = 0
        self.machine.start_operation()
        with self.assertRaises(ValueError):
            self.machine.process_water(150)

    def test_sediment_free_water_output(self):
        self.machine.start_operation()
        self.machine.process_water()
        for attribute, value in vars(sediment_free_water).items():
            self.assertEqual(
                getattr(self.machine.output_tank.water, attribute),
                value
            )

    def test_output_water_is_independent(self):
        self.machine.start_operation()
        self.machine.process_water()
        self.assertIsNot(
            self.machine.output_tank.water,
            sediment_free_water
        )

    def test_original_water_unchanged(self):
        original_water = deepcopy(self.input_tank.water)
        self.machine.start_operation()
        self.machine.process_water()
        self.assertEqual(
            vars(self.input_tank.water),
            vars(original_water)
        )

    # Fault injection

    def test_failure_assigning_treated_water(self):
        self.machine.start_operation()
        initial_input_volume = self.input_tank.current_volume
        initial_output_volume = self.output_tank.current_volume
        with patch(
            "system.sediment_filter.deepcopy",
            side_effect=RuntimeError("Filter output failure")
        ):
            with self.assertRaises(RuntimeError):
                self.machine.process_water()
        self.assertEqual(
            self.input_tank.current_volume, 1000
        )
        self.assertEqual(
            self.output_tank.current_volume, 0
        )
        self.assertEqual(
            self.machine.total_processed, 0
        )
        self.assertTrue(self.machine.is_running)