import unittest
from unittest.mock import Mock, patch
from copy import deepcopy
from system.water import Water
from system.treatment_unit import TreatmentUnit
from system.water_tank import WaterTank
from system.water_valve import WaterValve
from system.water_sensor import WaterQualitySensor
from contextlib import redirect_stdout
from io import StringIO

class TestTreatmentUnit(unittest.TestCase):

    def setUp(self):
        self.input_tank = WaterTank("Input Tank", 50000, 1000)
        self.output_tank = WaterTank("Output Tank", 50000, 0)
        self.water_valve = WaterValve("Water valve")
        self.input_sensor = WaterQualitySensor("Input sensor")
        self.output_sensor = WaterQualitySensor("Output sensor")

        self.machine = TreatmentUnit(
            "machine_name",
            self.input_tank,
            self.output_tank,
            self.water_valve,
            self.input_sensor,
            self.output_sensor
        )
            
        self.raw_water = Water(
            temperature=22,
            turbidity=80,
            suspended_solids=100,
            ph=6.8,
            tds=800,
            conductivity=1200,
            hardness=250,
            alkalinity=120,
            free_chlorine=0,
            organic_matter=15,
            bacteria_count=100000
        )

        self.input_tank.water = self.raw_water

        self.sediment_free_water = Water(
            temperature=22,
            turbidity=10,
            suspended_solids=10,
            ph=6.8,
            tds=800,
            conductivity=1200,
            hardness=250,
            alkalinity=120,
            free_chlorine=0,
            organic_matter=15,
            bacteria_count=100000
        )

        self.output_tank.water = self.sediment_free_water

    # Constructor validation

    def test_treatment_unit_creation(self):
        self.assertEqual(self.machine.name, "machine_name")
        self.assertIs(self.machine.input_tank, self.input_tank)
        self.assertIs(self.machine.output_tank, self.output_tank)
        self.assertIs(self.machine.water_valve, self.water_valve)
        self.assertIs(self.machine.input_sensor, self.input_sensor)
        self.assertIs(self.machine.output_sensor, self.output_sensor)
        self.assertEqual(self.machine.max_processing_capacity, 1000)
        self.assertEqual(self.machine.min_operating_volume, 500)
        self.assertEqual(self.machine.exhaustion, 0)
        self.assertEqual(self.machine.exhaustion_limit, 95)
        self.assertEqual(self.machine.exhaustion_factor, 100)
        self.assertEqual(self.machine.total_processed, 0)
        self.assertEqual(self.machine.is_running, False)

    def test_invalid_input_tank(self):
        with self.assertRaises(TypeError):
            TreatmentUnit(
            "machine_name",
            "input_tank",
            self.output_tank,
            self.water_valve,
            self.input_sensor,
            self.output_sensor
        )

    def test_invalid_output_tank(self):
        with self.assertRaises(TypeError):
            TreatmentUnit(
            "machine_name",
            self.input_tank,
            "output_tank",
            self.water_valve,
            self.input_sensor,
            self.output_sensor
        )

    def test_invalid_water_valve(self):
        with self.assertRaises(TypeError):
            TreatmentUnit(
            "machine_name",
            self.input_tank,
            self.output_tank,
            "water_valve",
            self.input_sensor,
            self.output_sensor
        )

    def test_invalid_input_sensor(self):
        with self.assertRaises(TypeError):
            TreatmentUnit(
            "machine_name",
            self.input_tank,
            self.output_tank,
            self.water_valve,
            "input_sensor",
            self.output_sensor
        )

    def test_invalid_output_sensor(self):
        with self.assertRaises(TypeError):
            TreatmentUnit(
            "machine_name",
            self.input_tank,
            self.output_tank,
            self.water_valve,
            self.input_sensor,
            "output_sensor"
        )

    # start_operation() validation

    def test_start_operation_starting(self):
        self.machine.start_operation()
        self.assertEqual(self.machine.is_running, True)

    def test_double_start_operation(self):
        self.machine.start_operation()
        with self.assertRaises(RuntimeError):
            self.machine.start_operation()

    def test_insufficient_water(self):
        self.machine.input_tank.current_volume = 499
        with self.assertRaises(ValueError):
            self.machine.start_operation()

    def test_overflowing_input_tank(self):
        self.machine.input_tank.current_volume = 1001
        with self.assertRaises(ValueError):
            self.machine.start_operation()

    def test_minimum_water_required_input_tank(self):
        self.machine.input_tank.current_volume = 500
        self.machine.start_operation()
        self.assertEqual(self.machine.is_running, True)

    def test_maximum_water_required_input_tank(self):
        self.machine.input_tank.current_volume = 1000
        self.machine.start_operation()
        self.assertEqual(self.machine.is_running, True)

    def test_reject_exhausted_machine(self):
        self.machine.exhaustion = 95
        with self.assertRaises(RuntimeError):
            self.machine.start_operation()

    def test_open_valve(self):
        self.machine.start_operation()
        self.assertEqual(self.machine.water_valve.is_open, True)

    def test_input_sensor(self):
        self.input_tank.water = self.raw_water
        output = StringIO()
        with redirect_stdout(output):
            self.input_sensor.inspect(self.input_tank.water)
        for attribute, value in vars(self.raw_water).items():
            self.assertIn(f"{attribute}: {value}", output.getvalue())

    # process_water() validation

    def test_start_processing(self):
        with self.assertRaises(RuntimeError):
            self.machine.process_water(80)

    def test_invalid_recovery_rate(self):
        self.machine.start_operation()
        with self.assertRaises(ValueError):
            self.machine.process_water(290)

    def test_string_invalid_recovery_rate(self):
        self.machine.start_operation()
        with self.assertRaises(ValueError):
            self.machine.process_water("Hello")

    def test_bool_invalid_recovery_rate(self):
        self.machine.start_operation()
        with self.assertRaises(ValueError):
            self.machine.process_water(True)

    def test_insufficient_water_to_process(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 0
        self.machine.input_tank.current_volume = 400
        with self.assertRaises(ValueError):
            self.machine.process_water(80)

    def test_non_empty_output_tank(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 500
        self.machine.input_tank.current_volume = 750
        with self.assertRaises(RuntimeError):
            self.machine.process_water(80)

    def test_correct_output_volume_calculation(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 0
        self.machine.input_tank.current_volume = 1000
        self.machine.process_water(80)
        self.assertEqual(self.machine.output_tank.current_volume, 800)

    def test_input_volume_removed_after_processing(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 0
        self.machine.input_tank.current_volume = 1000
        self.machine.process_water(80)
        self.assertEqual(self.machine.input_tank.current_volume, 0)

    def test_exhaustion_calculation(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 0
        self.machine.input_tank.current_volume = 1000
        self.machine.process_water(80)
        self.assertEqual(self.machine.exhaustion, 10)

    def test_total_processed_calculation(self):
        self.machine.start_operation()
        self.machine.output_tank.current_volume = 0
        self.machine.input_tank.current_volume = 1000
        self.machine.process_water(80)
        self.assertEqual(self.machine.total_processed, 1000)

    def test_animated_water_processing(self):
        self.machine.start_operation()
        updates = []
        self.machine.process_water(
            80,
            on_update=lambda: updates.append(
                (
                    self.input_tank.current_volume,
                    self.output_tank.current_volume
                )
            ),
            delay=0,
            steps=4
        )
        self.assertEqual(len(updates), 4)
        self.assertEqual(
            updates,
            [
                (750, 200),
                (500, 400),
                (250, 600),
                (0, 800)
            ]
        )
        self.assertEqual(self.machine.exhaustion, 10)
        self.assertEqual(self.machine.total_processed, 1000)

    def test_animated_processing_delay(self):
        self.machine.start_operation()
        with patch("system.treatment_unit.time.sleep") as mocked_sleep:
            self.machine.process_water(
                80,
                on_update=lambda: None,
                delay=0.1,
                steps=4
            )
        self.assertEqual(mocked_sleep.call_count, 3)
        mocked_sleep.assert_called_with(0.1)

    # stop_operation() validation

    def test_stopping_operation(self):
        self.machine.start_operation()
        self.machine.stop_operation()
        self.assertEqual(self.machine.is_running, False)

    def test_double_stopping_operation(self):
        with self.assertRaises(RuntimeError):
            self.machine.stop_operation()

    def test_closing_water_valve(self):
        self.machine.start_operation()
        self.machine.stop_operation()
        self.assertEqual(self.machine.water_valve.is_open, False)        

    def test_output_sensor(self):
        output = StringIO()
        with redirect_stdout(output):
            self.machine.start_operation()
            self.machine.stop_operation()

        for attribute, value in vars(self.sediment_free_water).items():
            self.assertIn(f"{attribute}: {value}", output.getvalue())

    # clean_filters() validation

    def test_cleaning_filters(self):
        self.machine.exhaustion = 100
        self.machine.clean_filters()
        self.assertEqual(self.machine.exhaustion, 0)

    def test_cleaning_clean_filters(self):
        with self.assertRaises(RuntimeError):
                self.machine.clean_filters()

    def test_cleaning_filters_while_running(self):
        self.machine.start_operation()
        with self.assertRaises(RuntimeError):
            self.machine.clean_filters()

    def test_cleaning_filters_at_exhaustion_limit(self):
        self.machine.exhaustion = 95
        self.machine.clean_filters()
        self.assertEqual(self.machine.exhaustion, 0)


    # Fault Injection and Negative Testing
    # Pump failure tests

    def test_valve_failure_during_opening(self):
        self.water_valve.open_valve = Mock(
            side_effect=RuntimeError("Valve failed to open")
        )
        with self.assertRaises(RuntimeError):
            self.machine.start_operation()
        self.assertFalse(self.machine.is_running)
        self.assertFalse(self.water_valve.is_open)

    def test_valve_failure_during_closing(self):
        self.water_valve.close_valve = Mock(
            side_effect=RuntimeError("Valve failed to close")
        )
        self.machine.start_operation()
        with self.assertRaises(RuntimeError):
            self.machine.stop_operation()
        self.assertTrue(self.machine.is_running)
        self.assertTrue(self.water_valve.is_open)

    def test_input_sensor_failure(self):
        self.input_sensor.inspect = Mock(
            side_effect=RuntimeError("Input sensor failure")
        )
        with self.assertRaises(RuntimeError):
            self.machine.start_operation()
        self.assertFalse(self.machine.is_running)
        self.assertFalse(self.water_valve.is_open)

    def test_output_sensor_failure(self):
        self.machine.start_operation()
        self.machine.process_water(80)
        self.output_sensor.inspect = Mock(
            side_effect=RuntimeError("Output sensor failure")
        )
        with self.assertRaises(RuntimeError):
            self.machine.stop_operation()
        self.assertFalse(self.water_valve.is_open)
        self.assertFalse(self.machine.is_running)

    def test_input_sensor_receives_invalid_water(self):
        self.input_tank.water = None
        with self.assertRaises(ValueError):
            self.machine.start_operation()
        self.assertFalse(self.machine.is_running)
        self.assertFalse(self.water_valve.is_open)

    def test_processing_failure_preserves_water_volumes(self):
        self.machine.start_operation()
        initial_input_volume = self.input_tank.current_volume
        initial_output_volume = self.output_tank.current_volume
        initial_total_processed = self.machine.total_processed
        # Simulate corrupted internal treatment-unit state
        self.machine.exhaustion = None
        with self.assertRaises(TypeError):
            self.machine.process_water(80)
        self.assertEqual(
            self.input_tank.current_volume, initial_input_volume
        )
        self.assertEqual(
            self.output_tank.current_volume, initial_output_volume
        )
        self.assertEqual(
            self.machine.total_processed, initial_total_processed
        )
        self.assertIsNone(self.machine.exhaustion)
        self.assertTrue(self.machine.is_running)