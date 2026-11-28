from domain.interfaces.switchable import Switchable
from domain.interfaces.openable import Openable
from domain.interfaces.temperature_controllable import TemperatureControllable


class DeviceService:

    def turn_on(self, device):
        if isinstance(device, Switchable):
            device.turn_on()
        else:
            raise ValueError(f"{device.name} cannot be turned on.")

    def turn_off(self, device):
        if isinstance(device, Switchable):
            device.turn_off()
        else:
            raise ValueError(f"{device.name} cannot be turned off.")

    def open(self, device):
        if isinstance(device, Openable):
            device.open()
        else:
            raise ValueError(f"{device.name} cannot be opened.")

    def close(self, device):
        if isinstance(device, Openable):
            device.close()
        else:
            raise ValueError(f"{device.name} cannot be closed.")

    def set_temperature(self, device, temperature):
        if isinstance(device, TemperatureControllable):
            device.set_temperature(temperature)
        else:
            raise ValueError(
                f"{device.name} does not support temperature control."
            )

    def get_status(self, device):
        return device.get_status()