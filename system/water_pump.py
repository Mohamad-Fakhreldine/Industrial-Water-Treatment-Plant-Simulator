
import time


class WaterPump:
    def __init__(self, name, flow_rate):
        self.name = name
        self.flow_rate = flow_rate
        self.is_running = False
        self.total_transferred_water = 0

    def start(self):
        if not self.is_running:
            self.is_running = True

    def stop(self):
        if self.is_running:
            self.is_running = False

    def pump_water(
        self,
        source_tank,
        destination_tank,
        duration,
        on_update=None,
        delay=0.05,
        steps=20,
        keep_running=False
    ):
        if self.is_running:
            try:
                requested_volume = duration * self.flow_rate
                actual_water = min(
                    requested_volume,
                    source_tank.current_volume,
                    destination_tank.capacity - destination_tank.current_volume
                )

                if actual_water == 0:
                    print("Water cannot be pumped.")
                    return

                if (
                    destination_tank.current_volume > 0
                    and not destination_tank.water.has_same_quality(
                        source_tank.water
                    )
                ):
                    print("Cannot mix different water batches.")
                    return

                if destination_tank.current_volume == 0:
                    destination_tank.water = source_tank.water

                if on_update is None:
                    self.total_transferred_water += actual_water
                    source_tank.current_volume -= actual_water
                    destination_tank.current_volume += actual_water

                    if source_tank.current_volume == 0:
                        source_tank.water = None

                    return

                starting_source = source_tank.current_volume
                starting_destination = destination_tank.current_volume

                for step in range(1, steps + 1):
                    transferred = actual_water * step / steps
                    previous_transferred = actual_water * (step - 1) / steps
                    increment = transferred - previous_transferred

                    source_tank.current_volume = starting_source - transferred
                    destination_tank.current_volume = (
                        starting_destination + transferred
                    )
                    self.total_transferred_water += increment

                    if source_tank.current_volume < 0.000001:
                        source_tank.current_volume = 0

                    if on_update:
                        on_update()

                    if delay > 0 and step < steps:
                        time.sleep(delay)

                if source_tank.current_volume == 0:
                    source_tank.water = None

            finally:
                if not keep_running:
                    self.stop()
