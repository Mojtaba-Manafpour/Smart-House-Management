from application.user_service import UserService
from application.house_service import HouseService
from domain.house import House
from domain.room import Room
from domain.user import User

from domain.devices.light import Light
from domain.devices.door import Door
from domain.devices.temperature import TemperatureSensor
from domain.devices.fridge import Fridge


from application.device_service import DeviceService

from presentation.dashboard import Dashboard


# -------------------------
# Create House
# -------------------------

device_service = DeviceService()

house = House(1, "My Smart House")

house_service = HouseService(house)

# -------------------------
# Create Rooms
# -------------------------

living_room = Room(1, "Living Room")
bedroom = Room(2, "Bedroom")
kitchen = Room(3, "Kitchen")


house.add_room(living_room)
house.add_room(bedroom)
house.add_room(kitchen)


# -------------------------
# Create Devices
# -------------------------

living_light = Light(1, "Living Room Light")
living_door = Door(2, "Living Room Door")
living_temperature = TemperatureSensor(
    3,
    "Living Room Temperature",
    23.0
)

kitchen_light = Light(4, "Kitchen Light")
fridge = Fridge(5, "Fridge")


# -------------------------
# Add Devices to Rooms
# -------------------------

living_room.add_device(living_light)
living_room.add_device(living_door)
living_room.add_device(living_temperature)

kitchen.add_device(kitchen_light)
kitchen.add_device(fridge)


device = house_service.get_device(5)


# -------------------------
# Create Users
# -------------------------

user_service = UserService(house)

admin = User(1, "Admin", "admin")
resident = User(2, "John", "resident")

house.add_user(admin)
house.add_user(resident)


# -------------------------
# Test Devices
# -------------------------

device_service.turn_on(living_light)
device_service.open(living_door)
device_service.turn_on(fridge)
device_service.set_temperature(fridge, 4)


# -------------------------
# Display Results
# -------------------------

print("House:", house.name)

print("\nRooms:")

for room in house.rooms:
    print("-", room.name)

    for device in room.devices:
        print("   ", device.name, "->", device.get_status())


print("\nUsers:")

for user in house.users:
    print("-", user.name, "(", user.role, ")")


print("\nAll Devices:")

for device in house_service.get_all_devices():
    print("-", device.device_id, device.name)

house_service.get_all_devices()


house_service.get_device(5)

print("\nDevice with ID 5:")
print(device.name)
print(device.get_status())

print("\n--- HouseService Test ---")

print("\nAll Devices:")

for device in house_service.get_all_devices():
    print(
        f"- ID: {device.device_id} | "
        f"Name: {device.name} | "
        f"Status: {device.get_status()}"
    )

print("\nFinding Device with ID 5:")

device = house_service.get_device(5)

print(f"Found: {device.name}")
print(f"Status: {device.get_status()}")

print("\n--- UserService Test ---")

print("\nAll Users:")

for user in user_service.get_users():
    print(
        f"- ID: {user.user_id} | "
        f"Name: {user.name} | "
        f"Role: {user.role}"
    )

print("\nFinding User with ID 1:")

user = user_service.get_user(1)

print(f"Found: {user.name}")
print(f"Role: {user.role}")


user_service = UserService(house)

dashboard = Dashboard(
    house_service,
    device_service,
    user_service
)

