import unittest
from system.water_tank import WaterTank
from system.water import Water
from unittest.mock import patch

class TestWaterTank(unittest.TestCase):

    # Creation validation

    def test_tank_creation(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        self.assertEqual(tank.name, "Test Tank")
        self.assertEqual(tank.capacity, 50000)
        self.assertEqual(tank.current_volume, 10000)

    # get_fill_percentage() method validation

    def test_tank_percentage(self):
        tank = WaterTank("Test Tank", 50000, 25000)
        self.assertEqual(tank.get_fill_percentage(), 50)

    # remove_water() method validation
    
    def test_remove_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        tank.remove_water(5000)
        self.assertEqual(tank.current_volume, 5000)

    def test_string_remove_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(TypeError):
            tank.remove_water("hello")

    def test_bool_remove_water(self):
        tank = WaterTank("Test Tank", 50000, 5000)
        with self.assertRaises(TypeError):
            tank.remove_water(True)

    def test_removing_zero_water(self):
        tank = WaterTank("Test Tank", 50000, 5000)
        with self.assertRaises(ValueError):
            tank.remove_water(0)

    def test_removing_negative_water(self):
        tank = WaterTank("Test Tank", 50000, 5000)
        with self.assertRaises(ValueError):
            tank.remove_water(-2000)

    def test_underflow(self):
        tank = WaterTank("Test Tank", 50000, 3000)
        with self.assertRaises(ValueError):
            tank.remove_water(5000)
        self.assertEqual(tank.current_volume, 3000)

    def test_empty_tank(self):
        tank = WaterTank("Test Tank", 50000, 50000)
        tank.remove_water(50000)
        self.assertEqual(tank.current_volume, 0)

    # add_water() method validation

    def test_add_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        tank.add_water(5000)
        self.assertEqual(tank.current_volume, 15000)

    def test_full_tank(self):
        tank = WaterTank("Test Tank", 50000, 0)
        tank.add_water(50000)
        self.assertEqual(tank.current_volume, 50000)

    def test_string_add_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(TypeError):
            tank.add_water("hello")

    def test_bool_add_water(self):
        tank = WaterTank("Test Tank", 50000, 25000)
        with self.assertRaises(TypeError):
            tank.add_water(False)

    def test_adding_zero_water(self):
        tank = WaterTank("Test Tank", 50000, 5000)
        with self.assertRaises(ValueError):
            tank.add_water(0)

    def test_adding_negative_water(self):
        tank = WaterTank("Test Tank", 50000, 5000)
        with self.assertRaises(ValueError):
            tank.add_water(-5000)

    def test_overflow(self):
        tank = WaterTank("Test Tank", 50000, 47000)
        with self.assertRaises(ValueError):
            tank.add_water(5000)
        self.assertEqual(tank.current_volume, 47000)

    # Constructor Validation

    def test_string_capacity(self):
        with self.assertRaises(TypeError):
            tank = WaterTank("Test Tank", "hello", 3000)

    def test_string_current_volume(self):
        with self.assertRaises(TypeError):
            tank = WaterTank("Test Tank", 50000, "hello")

    def test_negative_capacity(self):
        with self.assertRaises(ValueError):
            tank = WaterTank("Test Tank", -50000, 3000)

    def test_zero_capacity(self):
        with self.assertRaises(ValueError):
            tank = WaterTank("Test Tank", 0, 3000)

    def test_negative_current_volume(self):
        with self.assertRaises(ValueError):
            tank = WaterTank("Test Tank", 50000, -3000)

    def test_zero_current_volume(self):
        tank = WaterTank("Test Tank", 50000, 0)
        self.assertEqual(tank.current_volume, 0)

    def test_bool_capacity(self):
        with self.assertRaises(TypeError):
            tank = WaterTank("Test Tank", True, 10000)

    def test_bool_current_volume(self):
        with self.assertRaises(TypeError):
            tank = WaterTank("Test Tank", 50000, True)

    def test_current_volume_greater_than_capacity(self):
        with self.assertRaises(ValueError):
            tank = WaterTank("Test Tank", 5000, 10000)

    # Water filled tank validation

    def test_water_tank_with_water_object(self):
        water = Water(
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

        tank = WaterTank("Raw water tank", 100000, 100000, water)

        self.assertIs(tank.water, water)

    def test_water_tank_with_invalid_water_object(self):
        with self.assertRaises(TypeError):
            WaterTank("Raw water tank", 100000, 100000, "dirty water")

    def test_water_tank_without_water_object(self):
        tank = WaterTank("Empty tank", 100000, 0)

        self.assertIsNone(tank.water)

    def test_water_tank_with_boolean_water(self):
        with self.assertRaises(TypeError):
            WaterTank("Raw water tank", 100000, 100000, True)

    # Fault injection

    def test_adding_nan_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(ValueError):
            tank.add_water(float("nan"))
        self.assertEqual(tank.current_volume, 10000)

    def test_removing_nan_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(ValueError):
            tank.remove_water(float("nan"))    
        self.assertEqual(tank.current_volume, 10000)

    def test_tank_creation_with_nan_capacity(self):
        with self.assertRaises(ValueError):
            WaterTank("Test Tank", float("nan"), 10000)

    def test_tank_creation_with_nan_current_volume(self):
        with self.assertRaises(ValueError):
            WaterTank("Test Tank", 50000, float("nan"))

    def test_adding_infinite_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(ValueError):
            tank.add_water(float("inf"))
        self.assertEqual(tank.current_volume, 10000)

    def test_removing_infinite_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with self.assertRaises(ValueError):
            tank.remove_water(float("inf"))
        self.assertEqual(tank.current_volume, 10000)

    def test_tank_creation_with_infinite_capacity(self):
        with self.assertRaises(ValueError):
            WaterTank("Test Tank", float("inf"), 10000)

    def test_status_failure_during_add_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with patch.object(
            tank,
            "status",
            side_effect=RuntimeError("Status report failed")
        ):
            with self.assertRaises(RuntimeError):
                tank.add_water(5000)
        self.assertEqual(tank.current_volume, 15000)

    def test_status_failure_during_remove_water(self):
        tank = WaterTank("Test Tank", 50000, 10000)
        with patch.object(
            tank,
            "status",
            side_effect=RuntimeError("Status report failed")
        ):
            with self.assertRaises(RuntimeError):
                tank.remove_water(5000)
        self.assertEqual(tank.current_volume, 5000)