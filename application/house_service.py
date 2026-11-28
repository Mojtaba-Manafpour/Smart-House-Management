class HouseService:

    def __init__(self, house):
        self.house = house

    def get_rooms(self):
        return self.house.rooms

    def get_users(self):
        return self.house.users

    def get_all_devices(self):
        devices = []

        for room in self.house.rooms:
            devices.extend(room.devices)

        return devices

    def get_device(self, device_id):
        for device in self.get_all_devices():
            if device.device_id == device_id:
                return device

        raise ValueError(f"Device with ID {device_id} was not found.")

    def get_room(self, room_id):
        for room in self.house.rooms:
            if room.room_id == room_id:
                return room

        raise ValueError(f"Room with ID {room_id} was not found.")

    def add_room(self, room):
        self.house.add_room(room)

    def remove_room(self, room):
        self.house.remove_room(room)

    def add_device(self, room, device):
        room.add_device(device)

    def remove_device(self, room, device):
        room.remove_device(device)