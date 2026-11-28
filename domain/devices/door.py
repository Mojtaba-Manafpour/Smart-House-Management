from .device import Device
from ..interfaces.openable import Openable


class Door(Device, Openable):

    def __init__(self, device_id, name):
        super().__init__(device_id, name)
        self.is_open = False

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def get_status(self):
        return "OPEN" if self.is_open else "CLOSED"