import unittest
from unittest.mock import Mock
from contextlib import redirect_stdout
from io import StringIO
from copy import deepcopy
from system.plant_controller import PlantController
from system.water_tank import WaterTank
from system.water_pump import WaterPump
from system.water_valve import WaterValve
from system.water_sensor import WaterQualitySensor
from system.sediment_filter import SedimentFilter
from system.carbon_filter import CarbonFilter
from system.reverse_osmosis_filter import ReverseOsmosis
from system.water_profiles import raw_water

class TestPlantController(unittest.TestCase):

    def setUp(self):
        # Main storage tanks
        self.raw_water_tank = WaterTank(
            "Raw Water Tank", 5000, 5000, deepcopy(raw_water)
        )
        self.clean_water_tank = WaterTank(
            "Clean Water Tank", 5000, 0
        )

        # Treatment chambers and buffer tanks
        self.tanks = {
            "sediment_input": WaterTank(
                "Sediment Input Chamber", 1000, 0
            ),
            "sediment_output": WaterTank(
                "Sediment Output Chamber", 1000, 0
            ),
            "sediment_buffer": WaterTank(
                "Sediment Buffer Tank", 1000, 0
            ),
            "carbon_input": WaterTank(
                "Carbon Input Chamber", 1000, 0
            ),
            "carbon_output": WaterTank(
                "Carbon Output Chamber", 1000, 0
            ),
            "carbon_buffer": WaterTank(
                "Carbon Buffer Tank", 1000, 0
            ),
            "ro_input": WaterTank(
                "RO Input Chamber", 1000, 0
            ),
            "ro_output": WaterTank(
                "RO Output Chamber", 1000, 0
            )
        }

        # Pumps
        self.pumps = {
            "raw_to_sediment": WaterPump(
                "Raw to Sediment Pump", 1000
            ),
            "sediment_to_buffer": WaterPump(
                "Sediment to Buffer Pump", 1000
            ),
            "buffer_to_carbon": WaterPump(
                "Buffer to Carbon Pump", 1000
            ),
            "carbon_to_buffer": WaterPump(
                "Carbon to Buffer Pump", 1000
            ),
            "buffer_to_ro": WaterPump(
                "Buffer to RO Pump", 1000
            ),
            "ro_to_clean_water": WaterPump(
                "RO to Clean Water Pump", 1000
            )
        }

        # Sediment filter
        self.sediment_filter = SedimentFilter(
            "Sediment Filter",
            self.tanks["sediment_input"],
            self.tanks["sediment_output"],
            WaterValve("Sediment Valve"),
            WaterQualitySensor("Sediment Input Sensor"),
            WaterQualitySensor("Sediment Output Sensor")
        )

        # Carbon filter
        self.carbon_filter = CarbonFilter(
            "Carbon Filter",
            self.tanks["carbon_input"],
            self.tanks["carbon_output"],
            WaterValve("Carbon Valve"),
            WaterQualitySensor("Carbon Input Sensor"),
            WaterQualitySensor("Carbon Output Sensor")
        )

        # Reverse osmosis
        self.reverse_osmosis = ReverseOsmosis(
            "Reverse Osmosis",
            self.tanks["ro_input"],
            self.tanks["ro_output"],
            WaterValve("RO Valve"),
            WaterQualitySensor("RO Input Sensor"),
            WaterQualitySensor("RO Output Sensor")
        )

        # Plant controller
        self.controller = PlantController(
            self.raw_water_tank,
            self.clean_water_tank,
            self.sediment_filter,
            self.carbon_filter,
            self.reverse_osmosis,
            self.pumps,
            self.tanks
        )

    # Controller initialization

    def test_controller_initialization(self):
        self.assertIs(
            self.controller.raw_water_tank,
            self.raw_water_tank
        )
        self.assertIs(
            self.controller.clean_water_tank,
            self.clean_water_tank
        )
        self.assertIs(
            self.controller.sediment_filter,
            self.sediment_filter
        )
        self.assertIs(
            self.controller.carbon_filter,
            self.carbon_filter
        )
        self.assertIs(
            self.controller.reverse_osmosis,
            self.reverse_osmosis
        )
        self.assertEqual(len(self.controller.treatment_units), 3)
        self.assertIs(self.controller.pumps, self.pumps)
        self.assertIs(self.controller.tanks, self.tanks)
        self.assertFalse(self.controller.is_running)
        self.assertEqual(
            self.controller.total_batches_processed, 0
        )

    # Water transfer

    def test_successful_water_transfer(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Test Pump", 100)
        self.controller.transfer_water(
            pump, source, destination
        )
        self.assertEqual(source.current_volume, 400)
        self.assertEqual(destination.current_volume, 100)
        self.assertFalse(pump.is_running)

    def test_animated_water_transfer(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Test Pump", 100)
        updates = []

        self.controller.transfer_water(
            pump,
            source,
            destination,
            duration=1,
            on_update=lambda: updates.append(
                (source.current_volume, destination.current_volume)
            ),
            delay=0,
            steps=4
        )

        self.assertEqual(len(updates), 4)
        self.assertEqual(
            updates,
            [
                (475, 25),
                (450, 50),
                (425, 75),
                (400, 100)
            ]
        )
        self.assertFalse(pump.is_running)

    def test_transfer_limited_by_source_water(self):
        source = WaterTank(
            "Source", 1000, 50, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Test Pump", 100)
        self.controller.transfer_water(
            pump, source, destination
        )
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 50)
        self.assertFalse(pump.is_running)

    def test_transfer_limited_by_destination_capacity(self):
        water = deepcopy(raw_water)
        source = WaterTank(
            "Source", 1000, 500, water
        )
        destination = WaterTank(
            "Destination", 1000, 900, water
        )
        pump = WaterPump("Test Pump", 500)
        self.controller.transfer_water(
            pump, source, destination
        )
        self.assertEqual(source.current_volume, 400)
        self.assertEqual(destination.current_volume, 1000)
        self.assertFalse(pump.is_running)

    def test_failed_water_transfer(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = Mock()
        pump.name = "Faulty Pump"
        pump.flow_rate = 100
        with self.assertRaises(RuntimeError):
            self.controller.transfer_water(
                pump, source, destination
            )
        pump.start.assert_called_once()
        pump.pump_water.assert_called_once()
        pump.stop.assert_called_once()

    # Treatment unit operation

    def test_operate_treatment_unit(self):
        treatment_unit = Mock()
        treatment_unit.needs_cleaning.return_value = False
        self.controller.operate_treatment_unit(treatment_unit)
        treatment_unit.start_operation.assert_called_once()
        treatment_unit.process_water.assert_called_once()
        treatment_unit.stop_operation.assert_called_once()
        treatment_unit.clean_filters.assert_not_called()

    def test_clean_treatment_unit_when_needed(self):
        treatment_unit = Mock()
        treatment_unit.needs_cleaning.return_value = True
        with redirect_stdout(StringIO()):
            self.controller.operate_treatment_unit(treatment_unit)
        treatment_unit.clean_filters.assert_called_once()
        treatment_unit.start_operation.assert_called_once()
        treatment_unit.process_water.assert_called_once()
        treatment_unit.stop_operation.assert_called_once()

    def test_skip_cleaning_when_not_needed(self):
        treatment_unit = Mock()
        treatment_unit.needs_cleaning.return_value = False
        self.controller.operate_treatment_unit(treatment_unit)
        treatment_unit.clean_filters.assert_not_called()

    def test_animated_treatment_unit_operation(self):
        treatment_unit = Mock()
        treatment_unit.needs_cleaning.return_value = False
        callback = Mock()

        self.controller.operate_treatment_unit(
            treatment_unit,
            on_update=callback,
            delay=0,
            steps=4
        )

        treatment_unit.start_operation.assert_called_once()
        treatment_unit.process_water.assert_called_once_with(
            on_update=callback,
            delay=0,
            steps=4
        )
        treatment_unit.stop_operation.assert_called_once()

    # Plant operation

    def test_prevent_running_plant_twice(self):
        self.controller.is_running = True
        with self.assertRaises(RuntimeError):
            self.controller.run_plant()
        self.assertTrue(self.controller.is_running)
        self.assertEqual(
            self.controller.total_batches_processed, 0
        )

    def test_successful_plant_operation(self):
        with redirect_stdout(StringIO()):
            self.controller.run_plant()
        self.assertFalse(self.controller.is_running)
        self.assertEqual(
            self.controller.total_batches_processed, 1
        )
        self.assertGreater(
            self.clean_water_tank.current_volume, 0
        )
        # Intermediate buffer tanks should be empty
        self.assertEqual(
            self.tanks["sediment_buffer"].current_volume, 0
        )
        self.assertEqual(
            self.tanks["carbon_buffer"].current_volume, 0
        )
        # Treatment units should be stopped
        for unit in self.controller.treatment_units:
            self.assertFalse(unit.is_running)
        # Pumps should be stopped
        for pump in self.pumps.values():
            self.assertFalse(pump.is_running)

    def test_batch_counter_increment(self):
        with redirect_stdout(StringIO()):
            self.controller.run_plant()
            self.controller.run_plant()
        self.assertEqual(
            self.controller.total_batches_processed, 2
        )
        self.assertFalse(self.controller.is_running)

    def test_reset_running_state_after_failure(self):
        self.controller.transfer_water = Mock(
            side_effect=RuntimeError("Simulated transfer failure")
        )
        with self.assertRaises(RuntimeError):
            self.controller.run_plant()
        self.assertFalse(self.controller.is_running)
        self.assertEqual(
            self.controller.total_batches_processed, 0
        )

    # Fault Injection and Negative Testing
    # Pump failure tests

    def test_pump_failure_during_start(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Faulty Pump", 100)

        pump.start = Mock(
            side_effect=RuntimeError("Pump failed to start")
        )
        with self.assertRaises(RuntimeError):
            self.controller.transfer_water(
                pump, source, destination
            )
        self.assertEqual(source.current_volume, 500)
        self.assertEqual(destination.current_volume, 0)
        self.assertFalse(pump.is_running)

    def test_pump_failure_during_transfer(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Faulty Pump", 100)
        pump.pump_water = Mock(
            side_effect=RuntimeError("Pump failed during transfer")
        )
        with self.assertRaises(RuntimeError):
            self.controller.transfer_water(
                pump, source, destination
            )
        self.assertEqual(source.current_volume, 500)
        self.assertEqual(destination.current_volume, 0)
        self.assertFalse(pump.is_running)

    def test_pump_transfers_less_water_than_expected(self):
        source = WaterTank(
            "Source", 1000, 500, deepcopy(raw_water)
        )
        destination = WaterTank("Destination", 1000, 0)
        pump = WaterPump("Faulty Pump", 100)
        pump.pump_water = Mock()
        with self.assertRaises(RuntimeError):
            self.controller.transfer_water(
                pump, source, destination
            )
        self.assertFalse(pump.is_running)

    def test_treatment_unit_stops_after_processing_failure(self):
        treatment_unit = Mock()
        treatment_unit.needs_cleaning.return_value = False
        treatment_unit.process_water.side_effect = RuntimeError(
            "Processing failed"
        )
        with self.assertRaises(RuntimeError):
            self.controller.operate_treatment_unit(treatment_unit)
        treatment_unit.start_operation.assert_called_once()
        treatment_unit.process_water.assert_called_once()
        treatment_unit.stop_operation.assert_called_once()

    def test_plant_resets_after_treatment_failure(self):
        self.controller.sediment_filter.process_water = Mock(
            side_effect=RuntimeError("Sediment filtration failed")
        )
        self.controller.sediment_filter.output_sensor.inspect = Mock()
        with self.assertRaises(RuntimeError):
            self.controller.run_plant()
        self.assertFalse(self.controller.is_running)
        self.assertFalse(self.controller.sediment_filter.is_running)
        self.assertEqual(self.controller.total_batches_processed, 0)

if __name__ == "__main__":
    unittest.main()