import customtkinter as ctk

from domain.room import Room
from domain.devices.light import Light
from domain.devices.door import Door
from domain.devices.temperature import TemperatureSensor
from domain.devices.fridge import Fridge


class Dialogs:

    def __init__(self, parent, house_service, on_change):
        self.parent = parent
        self.house_service = house_service
        self.on_change = on_change

    def add_room(self):

        dialog = ctk.CTkToplevel(self.parent)
        dialog.title("Add Room")
        dialog.geometry("400x250")
        dialog.resizable(False, False)

        title = ctk.CTkLabel(
            dialog,
            text="Add New Room",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 15)
        )

        name_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="Room name",
            width=280
        )

        name_entry.pack(
            pady=10
        )

        def save_room():

            name = name_entry.get().strip()

            if not name:
                return

            room_id = max(
                [room.room_id for room in self.house_service.get_rooms()],
                default=0
            ) + 1

            room = Room(
                room_id,
                name
            )

            self.house_service.add_room(room)

            dialog.destroy()
            self.on_change()

        save_button = ctk.CTkButton(
            dialog,
            text="Add Room",
            width=120,
            command=save_room
        )

        save_button.pack(
            pady=20
        )

    def add_device(self, room):

        dialog = ctk.CTkToplevel(self.parent)

        dialog.title("Add Device")
        dialog.geometry("450x420")
        dialog.resizable(False, False)

        title = ctk.CTkLabel(
            dialog,
            text=f"Add Device to {room.name}",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 20)
        )

        # Device name
        name_entry = ctk.CTkEntry(
            dialog,
            width=300,
            placeholder_text="Device name"
        )

        name_entry.pack(
            pady=10
        )

        # Device type
        type_label = ctk.CTkLabel(
            dialog,
            text="Device Type"
        )

        type_label.pack(
            pady=(10, 5)
        )

        # Temperature
        temperature_entry = ctk.CTkEntry(
            dialog,
            width=300,
            placeholder_text="Initial temperature"
        )

        def update_temperature_field(choice):

            if choice in [
                "Temperature Sensor",
                "Fridge"
            ]:
                temperature_entry.pack(
                    pady=15
                )
            else:
                temperature_entry.pack_forget()

        device_type = ctk.CTkOptionMenu(
            dialog,
            width=300,
            values=[
                "Light",
                "Door",
                "Temperature Sensor",
                "Fridge"
            ],
            command=update_temperature_field
        )

        device_type.set("Light")

        device_type.pack(
            pady=5
        )

        def save_device():

            device_name = name_entry.get().strip()
            selected_type = device_type.get()

            if not device_name:
                return

            devices = self.house_service.get_all_devices()

            device_id = max(
                [device.device_id for device in devices],
                default=0
            ) + 1

            if selected_type == "Light":

                device = Light(
                    device_id,
                    device_name
                )

            elif selected_type == "Door":

                device = Door(
                    device_id,
                    device_name
                )

            elif selected_type == "Temperature Sensor":

                try:
                    temperature = float(
                        temperature_entry.get()
                    )
                except ValueError:
                    return

                device = TemperatureSensor(
                    device_id,
                    device_name,
                    temperature
                )

            elif selected_type == "Fridge":

                try:
                    temperature = float(
                        temperature_entry.get()
                    )
                except ValueError:
                    return

                device = Fridge(
                    device_id,
                    device_name,
                    temperature
                )

            else:
                return

            self.house_service.add_device(
                room,
                device
            )

            dialog.destroy()

            self.on_change()

        add_button = ctk.CTkButton(
            dialog,
            text="Add Device",
            width=140,
            command=save_device
        )

        add_button.pack(
            pady=20
        )