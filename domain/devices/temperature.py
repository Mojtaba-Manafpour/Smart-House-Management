from .device import Device


class TemperatureSensor(Device):

    def __init__(self, device_id, name, temperature=22.0):
        super().__init__(device_id, name)
        self.temperature = temperature

    def get_temperature(self):
        return self.temperature

    def get_status(self):
        return f"{self.temperature} °C"