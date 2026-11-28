from abc import ABC, abstractmethod


class TemperatureControllable(ABC):

    @abstractmethod
    def set_temperature(self, temperature):
        pass