from .device import Device
from ..interfaces.switchable import Switchable


class Light(Device, Switchable):

    def __init__(self, device_id, name):
        super().__init__(device_id, name)
        self.is_on = False

    def turn_on(self):
        self.is_on = True

    def turn_off(self):
        self.is_on = False

    def get_status(self):
        return "ON" if self.is_on else "OFF"