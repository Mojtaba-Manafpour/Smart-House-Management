from abc import ABC, abstractmethod


class Openable(ABC):

    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def close(self):
        pass