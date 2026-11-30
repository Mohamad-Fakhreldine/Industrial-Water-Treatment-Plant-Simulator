import unittest
from unittest.mock import patch
from system.water import Water
from system.water_tank import WaterTank
from system.water_pump import WaterPump

class TestWaterPump(unittest.TestCase):

    # Creation validation

    def test_water_pump_creation(self):
        pump = WaterPump("Water pump", 100)
        self.assertEqual(pump.name, "Water pump")
        self.assertEqual(pump.flow_rate, 100)
        self.assertEqual(pump.is_running, False)
        self.assertEqual(pump.total_transferred_water, 0)

    # start_pump() method validation

    def test_start_pump(self):
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.start()
        self.assertEqual(pump.is_running, True)

    # stop_pump() method validation

    def test_stop_pump(self):
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.stop()
        self.assertEqual(pump.is_running, False)

    # pump_water() method validation

    def test_pump_water(self):
        source = WaterTank("Test Tank", 50000, 25000)
        destination = WaterTank("Test Tank", 50000, 0)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 250)
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 25000)
        self.assertEqual(pump.is_running, False)
        self.assertEqual(pump.total_transferred_water, 25000)

    def test_insufficient_source_water(self):
        source = WaterTank("Test Tank", 50000, 20000)
        destination = WaterTank("Test Tank", 50000, 0)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 250)
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 20000)
        self.assertEqual(pump.is_running, False)
        self.assertEqual(pump.total_transferred_water, 20000)

    def test_insufficient_destination_space(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 20000, water)
        destination = WaterTank("Destination", 50000, 40000, water)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 200)
        self.assertEqual(source.current_volume, 10000)
        self.assertEqual(destination.current_volume, 50000)
        self.assertEqual(pump.is_running, False)
        self.assertEqual(pump.total_transferred_water, 10000)

    def test_impossible_transfer(self):
        source = WaterTank("Test Tank", 50000, 0)
        destination = WaterTank("Test Tank", 50000, 40000)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 200)
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 40000)
        self.assertEqual(pump.is_running, False)
        self.assertEqual(pump.total_transferred_water, 0)

    def test_pump_while_offline(self):
        source = WaterTank("Test Tank", 50000, 25000)
        destination = WaterTank("Test Tank", 50000, 0)
        pump = WaterPump("Water pump", 100)
        pump.pump_water(source, destination, 200)
        self.assertEqual(source.current_volume, 25000)
        self.assertEqual(destination.current_volume, 0)
        self.assertEqual(pump.is_running, False)

    # Water object transfer validation

    def create_water(self, turbidity=80):
        return Water(
            temperature=22,
            turbidity=turbidity,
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

    def test_pump_transfers_water_object(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 25000, water)
        destination = WaterTank("Destination", 50000, 0)
        pump = WaterPump("Water pump", 100)

        pump.start()
        pump.pump_water(source, destination, 100)

        self.assertIs(source.water, water)
        self.assertIs(destination.water, water)
        self.assertEqual(source.current_volume, 15000)
        self.assertEqual(destination.current_volume, 10000)

    def test_pump_clears_empty_source_water(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 10000, water)
        destination = WaterTank("Destination", 50000, 0)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 100)
        self.assertIsNone(source.water)
        self.assertIs(destination.water, water)
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 10000)

    def test_pump_rejects_different_water_batches(self):
        water1 = self.create_water(80)
        water2 = self.create_water(20)
        source = WaterTank("Source", 50000, 25000, water1)
        destination = WaterTank("Destination", 50000, 10000, water2)
        pump = WaterPump("Water pump", 100)
        pump.start()
        pump.pump_water(source, destination, 100)
        self.assertEqual(source.current_volume, 25000)
        self.assertEqual(destination.current_volume, 10000)
        self.assertIs(source.water, water1)
        self.assertIs(destination.water, water2)
        self.assertEqual(pump.total_transferred_water, 0)
        self.assertFalse(pump.is_running)

    def test_water_quality_check_failure(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 25000, water)
        destination = WaterTank("Destination", 50000, 10000, water)
        pump = WaterPump("Water pump", 100)
        pump.start()
        with patch.object(
            destination.water,
            "has_same_quality",
            side_effect=RuntimeError("Water quality check failed")
        ):
            with self.assertRaises(RuntimeError):
                pump.pump_water(source, destination, 100)
        self.assertEqual(source.current_volume, 25000)
        self.assertEqual(destination.current_volume, 10000)
        self.assertEqual(pump.total_transferred_water, 0)
        self.assertFalse(pump.is_running)

    def test_animated_pump_water(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 10000, water)
        destination = WaterTank("Destination", 50000, 0)
        pump = WaterPump("Water pump", 100)
        updates = []
        pump.start()
        pump.pump_water(
            source,
            destination,
            100,
            on_update=lambda: updates.append(
                (source.current_volume, destination.current_volume)
            ),
            delay=0,
            steps=4
        )
        self.assertEqual(len(updates), 4)
        self.assertEqual(source.current_volume, 0)
        self.assertEqual(destination.current_volume, 10000)
        self.assertEqual(pump.total_transferred_water, 10000)
        self.assertIsNone(source.water)
        self.assertIs(destination.water, water)
        self.assertFalse(pump.is_running)

    def test_animated_pump_partial_transfer_without_updates(self):
        water = self.create_water()
        source = WaterTank("Source", 50000, 10000, water)
        destination = WaterTank("Destination", 50000, 0)
        pump = WaterPump("Water pump", 100)

        class SilentCallback:
            def __bool__(self):
                return False

            def __call__(self):
                self.called = True

        callback = SilentCallback()
        pump.start()

        with patch("system.water_pump.time.sleep") as mocked_sleep:
            pump.pump_water(
                source,
                destination,
                50,
                on_update=callback,
                delay=0.1,
                steps=2,
                keep_running=True
            )

        self.assertEqual(source.current_volume, 5000)
        self.assertEqual(destination.current_volume, 5000)
        self.assertEqual(pump.total_transferred_water, 5000)
        self.assertIs(source.water, water)
        self.assertIs(destination.water, water)
        self.assertFalse(callback.called if hasattr(callback, "called") else False)
        mocked_sleep.assert_called_once_with(0.1)
        self.assertTrue(pump.is_running)