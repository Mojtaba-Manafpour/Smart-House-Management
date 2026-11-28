class Room:

    def __init__(self, room_id, name):
        self.room_id = room_id
        self.name = name
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)

    def remove_device(self, device):
        self.devices.remove(device)