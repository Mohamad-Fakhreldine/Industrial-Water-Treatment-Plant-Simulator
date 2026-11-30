from system.water_profiles import (
    raw_water,
    sediment_free_water,
    carbon_treated_water,
    clean_water
)
from system.water_tank import WaterTank
from system.water_pump import WaterPump
from system.water_valve import WaterValve
from system.water_sensor import WaterQualitySensor
from system.sediment_filter import SedimentFilter
from system.carbon_filter import CarbonFilter
from system.reverse_osmosis_filter import ReverseOsmosis
from system.plant_controller import PlantController

# Main Storage Tanks
raw_water_tank = WaterTank("Raw water tank", 100000, 100000, raw_water)
clean_water_tank = WaterTank("Clean Water Tank", 100000, 0)

# Plant Water Tanks
sediment_input_tank = WaterTank("Sediment Input Chamber", 1000, 0)
sediment_output_tank = WaterTank("Sediment Output Chamber", 1000, 0)

carbon_input_tank = WaterTank("Carbon Input Chamber", 1000, 0)
carbon_output_tank = WaterTank("Carbon Output Chamber", 1000, 0)

ro_input_tank = WaterTank("RO Input Chamber", 1000, 0)
ro_output_tank = WaterTank("RO Output Chamber", 1000, 0)

# Plant Intermediate Buffer Tanks
sediment_buffer_tank = WaterTank("Sediment-Free Buffer Tank", 10000, 0)
carbon_buffer_tank = WaterTank("Carbon-Treated Buffer Tank", 10000, 0)

# Plant Water Pumps
raw_to_sediment_pump = WaterPump("Raw to Sediment Pump", 1000)
sediment_to_buffer_pump = WaterPump("Sediment to Buffer Pump", 1000)

buffer_to_carbon_pump = WaterPump("Buffer to Carbon Pump", 1000)
carbon_to_buffer_pump = WaterPump("Carbon to Buffer Pump", 1000)

buffer_to_ro_pump = WaterPump("Buffer to RO Pump", 1000)
ro_to_clean_water_pump = WaterPump("RO to Clean Water Pump", 1000)

# Treatment Unit Valves
sediment_valve = WaterValve("Sediment Filter Valve")
carbon_valve = WaterValve("Carbon Filter Valve")
ro_valve = WaterValve("Reverse Osmosis Valve")

# Water Quality Sensors
sediment_input_sensor = WaterQualitySensor("Sediment Input Sensor")
sediment_output_sensor = WaterQualitySensor("Sediment Output Sensor")

carbon_input_sensor = WaterQualitySensor("Carbon Input Sensor")
carbon_output_sensor = WaterQualitySensor("Carbon Output Sensor")

ro_input_sensor = WaterQualitySensor("RO Input Sensor")
ro_output_sensor = WaterQualitySensor("RO Output Sensor")

# Treatment Units
sediment_filter = SedimentFilter(
    "Sediment Filter",
    sediment_input_tank,
    sediment_output_tank,
    sediment_valve,
    sediment_input_sensor,
    sediment_output_sensor
)

carbon_filter = CarbonFilter(
    "Carbon Filter",
    carbon_input_tank,
    carbon_output_tank,
    carbon_valve,
    carbon_input_sensor,
    carbon_output_sensor
)

reverse_osmosis = ReverseOsmosis(
    "Reverse Osmosis",
    ro_input_tank,
    ro_output_tank,
    ro_valve,
    ro_input_sensor,
    ro_output_sensor
)

# Plant Controller

pumps = {
    "raw_to_sediment": raw_to_sediment_pump,
    "sediment_to_buffer": sediment_to_buffer_pump,
    "buffer_to_carbon": buffer_to_carbon_pump,
    "carbon_to_buffer": carbon_to_buffer_pump,
    "buffer_to_ro": buffer_to_ro_pump,
    "ro_to_clean_water": ro_to_clean_water_pump
}

tanks = {
    "sediment_input": sediment_input_tank,
    "sediment_output": sediment_output_tank,
    "sediment_buffer": sediment_buffer_tank,
    "carbon_input": carbon_input_tank,
    "carbon_output": carbon_output_tank,
    "carbon_buffer": carbon_buffer_tank,
    "ro_input": ro_input_tank,
    "ro_output": ro_output_tank
}

controller = PlantController(
    raw_water_tank,
    clean_water_tank,
    sediment_filter,
    carbon_filter,
    reverse_osmosis,
    pumps,
    tanks
)

def get_plant_controller():
    return controller

if __name__ == "__main__":
    number_of_batches = int(input("\nEnter number of batches to process: "))
    for batch in range(number_of_batches):
        print(f"\nProcessing batch {batch + 1}/{number_of_batches}...")
        controller.run_plant()

print("\n--- Plant Status ---")
raw_water_tank.status()
sediment_buffer_tank.status()
carbon_buffer_tank.status()
clean_water_tank.status()

print(f"\nTotal batches processed: {controller.total_batches_processed}")