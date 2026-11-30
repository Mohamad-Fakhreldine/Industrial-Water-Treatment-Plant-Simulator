import unittest
from system.water import Water

class TestWater(unittest.TestCase):

    water_values = {
        "temperature": 22,
        "turbidity": 5,
        "suspended_solids": 10,
        "ph": 7,
        "tds": 300,
        "conductivity": 500,
        "hardness": 150,
        "alkalinity": 100,
        "free_chlorine": 0.5,
        "organic_matter": 2,
        "bacteria_count": 100
    }

    # Creation validation

    def test_water_creation(self):
        water = Water(**self.water_values)
        self.assertEqual(water.temperature, 22)
        self.assertEqual(water.turbidity, 5)
        self.assertEqual(water.suspended_solids, 10)
        self.assertEqual(water.ph, 7)
        self.assertEqual(water.tds, 300)
        self.assertEqual(water.conductivity, 500)
        self.assertEqual(water.hardness, 150)
        self.assertEqual(water.alkalinity, 100)
        self.assertEqual(water.free_chlorine, 0.5)
        self.assertEqual(water.organic_matter, 2)
        self.assertEqual(water.bacteria_count, 100)

    # Negative values validation

    def test_negative_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = -22
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = -5
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = -10
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = -7
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = -300
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = -500
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = -150
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = -100
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = -0.5
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = -2
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = -100
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    # Out of bounds ph validation

    def test_impossible_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = 15
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    # Boolean values validation

    def test_boolean_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_boolean_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = False
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    # String values validation

    def test_string_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    def test_string_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = "string"
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    # Integer bacteria_count validation

    def test_float_bacteria_count(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = 10.5
        with self.assertRaises(TypeError):
            Water(**invalid_values)

    # NaN water validation:

    def test_nan_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_nan_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = float("nan")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    # Negative infinity validation:

    def test_negative_infinity_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_negative_infinity_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = float("-inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    # Positive infinity validation:

    def test_positive_infinity_temperature_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["temperature"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_turbidity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["turbidity"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_suspended_solids_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["suspended_solids"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_ph_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["ph"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_tds_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["tds"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_conductivity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["conductivity"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_hardness_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["hardness"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_alkalinity_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["alkalinity"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_free_chlorine_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["free_chlorine"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_organic_matter_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["organic_matter"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    def test_positive_infinity_bacteria_count_water_creation(self):
        invalid_values = self.water_values.copy()
        invalid_values["bacteria_count"] = float("inf")
        with self.assertRaises(ValueError):
            Water(**invalid_values)

    # Mixing same water quality validation
    
    def test_has_same_quality_with_non_water_object(self):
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
        self.assertFalse(water.has_same_quality("not water"))