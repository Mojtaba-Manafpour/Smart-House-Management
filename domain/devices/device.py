from abc import ABC, abstractmethod


class Device(ABC):

    def __init__(self, device_id, name):
        self.device_id = device_id
        self.name = name

    @abstractmethod
    def get_status(self):
        pass