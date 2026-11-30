import unittest
from system.water_valve import WaterValve

class TestWaterValve(unittest.TestCase):

    # Creation validation

    def test_water_valve_creation(self):
        valve = WaterValve("Water valve")
        self.assertEqual(valve.name, "Water valve")
        self.assertEqual(valve.is_open, False)

    # open_valve() method validation

    def test_open_valve(self):
        valve = WaterValve("Water valve")
        valve.open_valve()
        self.assertEqual(valve.is_open, True)

    def test_open_opened_valve(self):
        valve = WaterValve("Water valve")
        valve.open_valve()
        valve.open_valve()
        self.assertEqual(valve.is_open, True)

    # close_valve() method validation
    
    def test_close_valve(self):
        valve = WaterValve("Water valve")
        valve.open_valve()
        valve.close_valve()
        self.assertEqual(valve.is_open, False)

    def test_close_closed_valve(self):
        valve = WaterValve("Water valve")
        valve.close_valve()
        self.assertEqual(valve.is_open, False)