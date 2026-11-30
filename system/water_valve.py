class WaterValve:
    def __init__(self, name):
        self.name = name
        self.is_open = False

    def open_valve(self):
        if not self.is_open:
            self.is_open = True

    def close_valve(self):
        if self.is_open:
            self.is_open = False