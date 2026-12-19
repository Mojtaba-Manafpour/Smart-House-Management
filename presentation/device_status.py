from domain.devices.light import Light
from domain.devices.door import Door
from domain.devices.temperature import TemperatureSensor
from domain.devices.fridge import Fridge


class DeviceStatus:

    @staticmethod
    def get_status_color(device, status_text):

        if isinstance(device, Light):

            if status_text == "ON":
                return "yellow"

            return "gray"

        if isinstance(device, Door):

            if status_text == "OPEN":
                return "green"

            return "red"

        if isinstance(device, Fridge):

            temperature = device.temperature

            if status_text.startswith("OFF"):
                return "gray"

            if temperature <= 6:
                return "blue"

            if temperature <= 14:
                return "orange"

            return "red"

        if isinstance(device, TemperatureSensor):

            temperature = device.get_temperature()

            if temperature <= 15:
                return "blue"

            if temperature <= 25:
                return "orange"

            return "red"

        return "gray"