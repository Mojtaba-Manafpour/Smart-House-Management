from .device import Device
from ..interfaces.switchable import Switchable
from ..interfaces.temperature_controllable import TemperatureControllable


class Fridge(Device, Switchable, TemperatureControllable):

    def __init__(self, device_id, name, temperature=4.0):
        super().__init__(device_id, name)
        self.is_on = False
        self.temperature = temperature

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def set_temperature(self, temperature):
        self.temperature = temperature

    def get_status(self):
        state = "ON" if self.is_on else "OFF"
        return f"{state}, {self.temperature} °C"