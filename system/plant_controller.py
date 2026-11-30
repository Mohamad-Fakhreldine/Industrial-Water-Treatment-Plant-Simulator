
class PlantController:
    def __init__(
        self,
        raw_water_tank,
        clean_water_tank,
        sediment_filter,
        carbon_filter,
        reverse_osmosis,
        pumps,
        tanks
    ):
        self.raw_water_tank = raw_water_tank
        self.clean_water_tank = clean_water_tank
        self.sediment_filter = sediment_filter
        self.carbon_filter = carbon_filter
        self.reverse_osmosis = reverse_osmosis
        self.treatment_units = [
            self.sediment_filter,
            self.carbon_filter,
            self.reverse_osmosis
        ]
        self.pumps = pumps
        self.tanks = tanks
        self.is_running = False
        self.total_batches_processed = 0

    def transfer_water(
        self,
        pump,
        source_tank,
        destination_tank,
        duration=1,
        on_update=None,
        delay=0.05,
        steps=20
    ):
        initial_volume = destination_tank.current_volume

        expected_transfer = min(
            pump.flow_rate * duration,
            source_tank.current_volume,
            destination_tank.capacity - initial_volume
        )

        pump.start()

        try:
            if on_update is None:
                pump.pump_water(
                    source_tank, destination_tank, duration
                )
            else:
                pump.pump_water(
                    source_tank,
                    destination_tank,
                    duration,
                    on_update=on_update,
                    delay=delay,
                    steps=steps
                )
        finally:
            pump.stop()

        actual_transfer = (
            destination_tank.current_volume - initial_volume
        )

        if actual_transfer != expected_transfer:
            raise RuntimeError(
                f"{pump.name}: Water transfer was unsuccessful."
            )

    def operate_treatment_unit(
        self,
        treatment_unit,
        on_update=None,
        delay=0.05,
        steps=20
    ):
        if treatment_unit.needs_cleaning():
            print(f"\nCleaning {treatment_unit.name}...")
            treatment_unit.clean_filters()

        treatment_unit.start_operation()

        try:
            if on_update is None:
                treatment_unit.process_water()
            else:
                treatment_unit.process_water(
                    on_update=on_update,
                    delay=delay,
                    steps=steps
                )
        finally:
            treatment_unit.stop_operation()

    def run_plant(
        self,
        on_update=None,
        delay=0.05,
        steps=20
    ):
        if self.is_running:
            raise RuntimeError("The plant is already running.")

        self.is_running = True

        try:
            # Stage 1: Raw water to sediment filter
            self.transfer_water(
                self.pumps["raw_to_sediment"],
                self.raw_water_tank,
                self.tanks["sediment_input"],
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            # Stage 2: Sediment filtration
            self.operate_treatment_unit(
                self.sediment_filter,
                on_update,
                delay,
                steps
            )

            # Stage 3: Sediment output to buffer
            self.transfer_water(
                self.pumps["sediment_to_buffer"],
                self.tanks["sediment_output"],
                self.tanks["sediment_buffer"],
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            # Stage 4: Sediment buffer to carbon filter
            self.transfer_water(
                self.pumps["buffer_to_carbon"],
                self.tanks["sediment_buffer"],
                self.tanks["carbon_input"],
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            # Stage 5: Carbon filtration
            self.operate_treatment_unit(
                self.carbon_filter,
                on_update,
                delay,
                steps
            )

            # Stage 6: Carbon output to buffer
            self.transfer_water(
                self.pumps["carbon_to_buffer"],
                self.tanks["carbon_output"],
                self.tanks["carbon_buffer"],
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            # Stage 7: Carbon buffer to RO
            self.transfer_water(
                self.pumps["buffer_to_ro"],
                self.tanks["carbon_buffer"],
                self.tanks["ro_input"],
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            # Stage 8: Reverse osmosis
            self.operate_treatment_unit(
                self.reverse_osmosis,
                on_update,
                delay,
                steps
            )

            # Stage 9: RO output to clean water storage
            self.transfer_water(
                self.pumps["ro_to_clean_water"],
                self.tanks["ro_output"],
                self.clean_water_tank,
                on_update=on_update,
                delay=delay,
                steps=steps
            )

            self.total_batches_processed += 1

            print(
                f"\nBatch {self.total_batches_processed} "
                "completed successfully."
            )

        finally:
            self.is_running = False
