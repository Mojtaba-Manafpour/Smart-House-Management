import customtkinter as ctk

import customtkinter as ctk

from domain.interfaces.switchable import Switchable
from domain.interfaces.openable import Openable
from domain.interfaces.temperature_controllable import TemperatureControllable

from domain.user import User
from application.user_service import UserService

from domain.devices.light import Light
from domain.devices.door import Door
from domain.devices.temperature import TemperatureSensor
from domain.devices.fridge import Fridge

from PIL import Image

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Dashboard:

    def __init__(self, house_service, device_service, user_service):
        self.house_service = house_service
        self.device_service = device_service
        self.user_service = user_service

        self.house_icon = ctk.CTkImage(
            light_image=Image.open("assets/house.png"),
            size=(30, 30)
        )

        self.dashboard_icon = ctk.CTkImage(
            light_image=Image.open("assets/dashboard.png"),
            size=(24, 24)
        )

        self.user_icon = ctk.CTkImage(
            light_image=Image.open("assets/user.png"),
            size=(24, 24)
        )

        self.light_icon = ctk.CTkImage(
            light_image=Image.open("assets/light.png"),
            size=(40, 40)
        )

        self.door_icon = ctk.CTkImage(
            light_image=Image.open("assets/door.png"),
            size=(40, 40)
        )

        self.temperature_icon = ctk.CTkImage(
            light_image=Image.open("assets/temperature.png"),
            size=(40, 40)
        )

        self.fridge_icon = ctk.CTkImage(
            light_image=Image.open("assets/fridge.png"),
            size=(40, 40)
        )

        self.default_icon = ctk.CTkImage(
            light_image=Image.open("assets/default.png"),
            size=(40, 40)
        )

        self.living_icon = ctk.CTkImage(
            light_image=Image.open("assets/living.png"),
            size=(40, 40)
        )

        self.kitchen_icon = ctk.CTkImage(
            light_image=Image.open("assets/kitchen.png"),
            size=(40, 40)
        )
    
        self.bedroom_icon = ctk.CTkImage(
            light_image=Image.open("assets/bedroom.png"),
            size=(40, 40)
        )

        self.room_icon = ctk.CTkImage(
            light_image=Image.open("assets/room.png"),
            size=(40, 40)
        )


        self.app = ctk.CTk()

        self.app.title("Smart House Management")
        self.app.geometry("1200x750")
        self.app.minsize(1000, 650)

        self.create_layout()

        self.app.mainloop()

    # --------------------------------------------------
    # MAIN LAYOUT
    # --------------------------------------------------

    def create_layout(self):

        self.sidebar = ctk.CTkFrame(
            self.app,
            width=220,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.main_area = ctk.CTkFrame(
            self.app,
            corner_radius=0
        )

        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.create_sidebar()
        self.create_main_area()

    # --------------------------------------------------
    # SIDEBAR
    # --------------------------------------------------

    def create_sidebar(self):

        logo = ctk.CTkLabel(
            self.sidebar,
            text="SMART HOUSE",
            image=self.house_icon,
            compound="top",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        logo.pack(
            padx=20,
            pady=(35, 50)
        )

        dashboard_button = ctk.CTkButton(
            self.sidebar,
            text="Dashboard",
            image=self.dashboard_icon,
            compound="left",
            height=45,
            anchor="w",
            command=self.show_dashboard
        )

        dashboard_button.pack(
            fill="x",
            padx=20,
            pady=5
        )

        users_button = ctk.CTkButton(
            self.sidebar,
            text="Users",
            image=self.user_icon,
            compound="left",
            height=45,
            anchor="w",
            command=self.show_users
        )

        users_button.pack(
            fill="x",
            padx=20,
            pady=5
        )

        settings_button = ctk.CTkButton(
            self.sidebar,
            text="Settings",
            image=self.default_icon,
            compound="left",
            height=45,
            anchor="w",
            command=self.show_settings
        )

        settings_button.pack(
            fill="x",
            padx=20,
            pady=5
        )

    def show_users(self):

        self.content.destroy()

        self.content = ctk.CTkScrollableFrame(
            self.main_area
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.create_users_content()

    def create_users_content(self):

        header = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=10, pady=(10, 15))

        title = ctk.CTkLabel(
            header,
            text="Users",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title.pack(side="left")

        add_user_button = ctk.CTkButton(
            header,
            text="+  Add User",
            width=110,
            height=30,
            command=self.show_add_user_dialog
        )
        add_user_button.pack(side="right")

        for user in self.house_service.get_users():
        
            user_card = ctk.CTkFrame(
                self.content,
                corner_radius=10
            )
            user_card.pack(
                fill="x",
                padx=5,
                pady=6
            )

            user_name = ctk.CTkLabel(
                user_card,
                text=user.name,
                image=self.user_icon,
                compound="left",
                font=ctk.CTkFont(
                    size=17,
                    weight="bold"
                )
            )

            user_name.pack(
                side="left",
                padx=20,
                pady=15
            )

            role = ctk.CTkLabel(
                user_card,
                text=user.role
            )
            role.pack(
                side="left",
                padx=10
            )

            remove_button = ctk.CTkButton(
                user_card,
                text="Remove",
                width=75,
                height=30,
                fg_color="#8B3A3A",
                hover_color="#A94442",
                command=lambda u=user: self.remove_user(u)
            )
            remove_button.pack(
                side="right",
                padx=15
            )
    
    def show_add_user_dialog(self):

        dialog = ctk.CTkToplevel(self.app)
        dialog.title("Add User")
        dialog.geometry("350x300")
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text="Add New User",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        ).pack(pady=(20, 15))

        name_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="User name"
        )
        name_entry.pack(
            padx=30,
            pady=10,
            fill="x"
        )

        role_entry = ctk.CTkEntry(
            dialog,
            placeholder_text="Role"
        )
        role_entry.pack(
            padx=30,
            pady=10,
            fill="x"
        )

        def add_user():

            name = name_entry.get().strip()
            role = role_entry.get().strip()

            if not name or not role:
                return

            users = self.user_service.get_users()

            if users:
                user_id = max(
                    user.user_id for user in users
                ) + 1
            else:
                user_id = 1

            user = User(
                user_id,
                name,
                role
            )

            self.user_service.add_user(user)

            dialog.destroy()
            self.show_users()

        ctk.CTkButton(
            dialog,
            text="Add User",
            command=add_user
        ).pack(pady=20)
    
    def show_settings(self):

        self.content.destroy()

        self.content = ctk.CTkScrollableFrame(
            self.main_area
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.create_settings_content()

    def create_settings_content(self):

        title = ctk.CTkLabel(
            self.content,
            text="Settings",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )
        title.pack(
            anchor="w",
            padx=10,
            pady=(10, 20)
        )

        appearance_card = ctk.CTkFrame(
            self.content,
            corner_radius=10
        )
        appearance_card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        house_name_card = ctk.CTkFrame(
            self.content,
            corner_radius=10
        )
        house_name_card.pack(
            fill="x",
            padx=5,
            pady=6
        )

        house_name_label = ctk.CTkLabel(
            house_name_card,
            text="House Name",
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            )
        )
        house_name_label.pack(
            side="left",
            padx=20,
            pady=15
        )

        house_name_entry = ctk.CTkEntry(
            house_name_card,
            width=200
        )
        house_name_entry.insert(
            0,
            self.house_service.house.name
        )
        house_name_entry.pack(
            side="left",
            padx=10,
            pady=10
        )

        save_name_button = ctk.CTkButton(
            house_name_card,
            text="Save",
            width=70,
            command=lambda: self.change_house_name(
                house_name_entry.get()
            )
        )
        save_name_button.pack(
            side="right",
            padx=20
        )

        appearance_label = ctk.CTkLabel(
            appearance_card,
            text="Appearance Mode",
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            )
        )
        appearance_label.pack(
            side="left",
            padx=20,
            pady=15
        )

        appearance_menu = ctk.CTkOptionMenu(
            appearance_card,
            values=["Dark", "Light", "System"],
            command=self.change_appearance
        )
        appearance_menu.set("Dark")
        appearance_menu.pack(
            side="right",
            padx=20,
            pady=10
        )

    def change_appearance(self, mode):

        ctk.set_appearance_mode(mode)
    
    def change_house_name(self, name):

        name = name.strip()

        if not name:
            return

        self.house_service.house.name = name
        self.update_header()
    
    # --------------------------------------------------
    # MAIN AREA
    # --------------------------------------------------

    def create_main_area(self):

        self.header = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.header.pack(
            fill="x",
            padx=30,
            pady=(25, 10)
        )

        self.title = ctk.CTkLabel(
            self.header,
            text=self.house_service.house.name,
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        self.title.pack(side="left")

        status = ctk.CTkLabel(
            self.header,
            text="●  System Online",
            font=ctk.CTkFont(size=15)
        )

        status.pack(side="right")

        self.create_dashboard_content()

    def update_header(self):

        self.title.configure(
            text=self.house_service.house.name
        )
    
    # --------------------------------------------------
    # DASHBOARD CONTENT
    # --------------------------------------------------

    def create_dashboard_content(self):

        self.device_buttons = {}

        self.device_status_labels = {}

        self.content = ctk.CTkScrollableFrame(
            self.main_area
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )

        self.create_overview()
        self.create_rooms()

    # --------------------------------------------------
    # OVERVIEW
    # --------------------------------------------------

    def create_overview(self):

        rooms = self.house_service.get_rooms()
        devices = self.house_service.get_all_devices()
        users = self.house_service.get_users()

        title = ctk.CTkLabel(
            self.content,
            text="Overview",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        title.pack(
            anchor="w",
            padx=10,
            pady=(10, 15)
        )

        stats_frame = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        stats_frame.pack(
            fill="x",
            padx=5,
            pady=(0, 20)
        )

        self.create_stat_card(
            stats_frame,
            "ROOMS",
            len(rooms)
        )

        self.create_stat_card(
            stats_frame,
            "DEVICES",
            len(devices)
        )

        self.create_stat_card(
            stats_frame,
            "USERS",
            len(users)
        )

    # --------------------------------------------------
    # STAT CARD
    # --------------------------------------------------

    def create_stat_card(self, parent, title, value):

        card = ctk.CTkFrame(
            parent,
            height=100
        )

        card.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        value_label = ctk.CTkLabel(
            card,
            text=str(value),
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        value_label.pack(
            pady=(15, 0)
        )

        title_label = ctk.CTkLabel(
            card,
            text=title
        )

        title_label.pack()

    # --------------------------------------------------
    # ROOMS
    # --------------------------------------------------

    def create_rooms(self):

        rooms_header = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        rooms_header.pack(
            fill="x",
            padx=10,
            pady=(10, 15)
        )

        title = ctk.CTkLabel(
            rooms_header,
            text="Rooms",
            font=ctk.CTkFont(size=22, weight="bold")
        )

        title.pack(side="left")

        add_room_button = ctk.CTkButton(
            rooms_header,
            text="+  Add Room",
            width=120,
            command=self.show_add_room_dialog
        )

        add_room_button.pack(side="right")


        for room in self.house_service.get_rooms():

            room_card = ctk.CTkFrame(
                self.content
            )

            room_card.pack(
                fill="x",
                padx=5,
                pady=8
            )

            room_header = ctk.CTkFrame(
                room_card,
                fg_color="transparent"
            )
            
            room_header.pack(
                fill="x",
                padx=20,
                pady=(15, 10)
            )
            
            room_name = room.name.lower()

            if "bedroom" in room_name:
                room_icon = self.bedroom_icon
            elif "kitchen" in room_name:
                room_icon = self.kitchen_icon
            elif "living room" in room_name:
                room_icon = self.living_icon
            else:
                room_icon = self.room_icon

            room_title = ctk.CTkLabel(
                room_header,
                text=room.name,
                image=room_icon,
                compound="left",
                font=ctk.CTkFont(
                    size=20,
                    weight="bold"
                )
            )
            
            room_title.pack(side="left")
            
            remove_button = ctk.CTkButton(
                room_header,
                text="Remove Room",
                width=110,
                height=30,
                fg_color="#8B3A3A",
                hover_color="#A94442",
                command=lambda r=room: self.remove_room(r)
            )

            remove_button.pack(side="right")

            room_separator = ctk.CTkFrame(
                room_card,
                height=2,
                fg_color="gray25"
            )

            room_separator.pack(
                fill="x",
                padx=20,
                pady=(0, 10)
            )

            add_device_button = ctk.CTkButton(
                room_header,
                text="+  Add Device",
                width=110,
                height=30,
                command=lambda r=room: self.show_add_device_dialog(r)
            )

            add_device_button.pack(
                side="right",
                padx=(0, 5)
            )

            # If the room has no devices
            if not room.devices:

                empty_label = ctk.CTkLabel(
                    room_card,
                    text="No devices in this room.",
                    text_color="gray"
                )

                empty_label.pack(
                    anchor="w",
                    padx=25,
                    pady=(0, 15)
                )

            for device in room.devices:

                self.create_device_card(
                    room_card,
                    device
                )

    def remove_room(self, room):

        self.house_service.remove_room(room)

        self.refresh_dashboard()

    def show_add_room_dialog(self):

        dialog = ctk.CTkToplevel(self.app)

        dialog.title("Add Room")
        dialog.geometry("400x220")

        dialog.resizable(False, False)

        title = ctk.CTkLabel(
            dialog,
            text="Add New Room",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 15)
        )

        name_entry = ctk.CTkEntry(
            dialog,
            width=280,
            placeholder_text="Room name"
        )

        name_entry.pack(
            pady=10
        )

        def add_room():

            room_name = name_entry.get().strip()

            if not room_name:
                return

            rooms = self.house_service.get_rooms()

            room_id = max(
                [room.room_id for room in rooms],
                default=0
            ) + 1

            from domain.room import Room

            room = Room(
                room_id,
                room_name
            )

            self.house_service.add_room(room)

            dialog.destroy()

            self.refresh_dashboard()

        add_button = ctk.CTkButton(
            dialog,
            text="Add Room",
            width=120,
            command=add_room
        )

        add_button.pack(
            pady=15
        )

    def show_add_device_dialog(self, room):

        dialog = ctk.CTkToplevel(self.app)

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

        def update_temperature_field(choice):
        
            if choice in ["Temperature Sensor", "Fridge"]:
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

        # Temperature
        temperature_entry = ctk.CTkEntry(
            dialog,
            width=300,
            placeholder_text="Initial temperature"
        )


        def add_device():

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

                from domain.devices.light import Light

                device = Light(
                    device_id,
                    device_name
                )

            elif selected_type == "Door":

                from domain.devices.door import Door

                device = Door(
                    device_id,
                    device_name
                )

            elif selected_type == "Temperature Sensor":

                from domain.devices.temperature import TemperatureSensor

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

                from domain.devices.fridge import Fridge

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

            self.house_service.add_device(
                room,
                device
            )

            dialog.destroy()

            self.refresh_dashboard()

        add_button = ctk.CTkButton(
            dialog,
            text="Add Device",
            width=140,
            command=add_device
        )

        add_button.pack(
            pady=20
        )
    
    def remove_device(self, device):

        for room in self.house_service.get_rooms():

            if device in room.devices:
                self.house_service.remove_device(
                    room,
                    device
                )
                break

        self.refresh_dashboard()
    
    def remove_user(self, user):

        self.user_service.remove_user(user)

        self.show_users()
    
    # --------------------------------------------------
    # DEVICE CARD
    # --------------------------------------------------

    def create_device_card(self, parent, device):
    
        card = ctk.CTkFrame(
            parent,
            corner_radius=12
        )
    
        card.pack(
            fill="x",
            padx=15,
            pady=6
        )

        # Device icon
        if isinstance(device, Light):
            icon = self.light_icon
        elif isinstance(device, Door):
            icon = self.door_icon
        elif isinstance(device, TemperatureSensor):
            icon = self.temperature_icon
        elif isinstance(device, Fridge):
            icon = self.fridge_icon
        else:
            icon = self.default_icon
    
        icon_label = ctk.CTkLabel(
            card,
            text="",
            image=icon
        )
    
        icon_label.pack(
            side="left",
            padx=(15, 8),
            pady=15
        )
    
        # Device information
        info_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
    
        info_frame.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5,
            pady=10
        )
    
        name = ctk.CTkLabel(
            info_frame,
            text=device.name,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            )
        )
    
        name.pack(
            anchor="w"
        )
    
        # Status
        status_text = self.device_service.get_status(device)
    
        status_color = self.get_status_color(
            device,
            status_text
        )
    
        status_label = ctk.CTkLabel(
            info_frame,
            text=f"●  {status_text}",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color=status_color
        )
    
        status_label.pack(
            anchor="w",
            pady=(3, 0)
        )
    
        self.device_status_labels[
            device.device_id
        ] = status_label
    
        # Separator
        separator = ctk.CTkFrame(
            card,
            width=2,
            height=40
        )
    
        separator.pack(
            side="right",
            padx=10,
            pady=10
        )
    
        # Controls
        controls_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )
    
        controls_frame.pack(
            side="right",
            padx=(5, 15),
            pady=10
        )
    
        self.create_device_buttons(
            controls_frame,
            device
        )

        remove_button = ctk.CTkButton(
            controls_frame,
            text="Remove",
            width=75,
            height=30,
            fg_color="#8B3A3A",
            hover_color="#A94442",
            command=lambda d=device: self.remove_device(d)
        )

        remove_button.pack(
            side="right",
            padx=5
        )
        # --------------------------------------------------
        # DEVICE BUTTONS
        # --------------------------------------------------

    def create_device_buttons(self, parent, device):

        self.device_buttons[device.device_id] = {}

        if isinstance(device, Switchable):

            on_button = ctk.CTkButton(
                parent,
                text="ON",
                width=70,
                command=lambda: self.turn_on(device)
            )
            on_button.pack(side="right", padx=5)

            off_button = ctk.CTkButton(
                parent,
                text="OFF",
                width=70,
                command=lambda: self.turn_off(device)
            )
            off_button.pack(side="right", padx=5)

            self.device_buttons[device.device_id]["on"] = on_button
            self.device_buttons[device.device_id]["off"] = off_button

        if isinstance(device, Openable):

            open_button = ctk.CTkButton(
                parent,
                text="OPEN",
                width=80,
                command=lambda: self.open(device)
            )
            open_button.pack(side="right", padx=5)

            close_button = ctk.CTkButton(
                parent,
                text="CLOSE",
                width=80,
                command=lambda: self.close(device)
            )
            close_button.pack(side="right", padx=5)

            self.device_buttons[device.device_id]["open"] = open_button
            self.device_buttons[device.device_id]["close"] = close_button

        if isinstance(device, TemperatureControllable):

            minus_button = ctk.CTkButton(
                parent,
                text="−",
                width=35,
                command=lambda: self.change_temperature(device, -1)
            )
            minus_button.pack(side="right", padx=3)

            plus_button = ctk.CTkButton(
                parent,
                text="+",
                width=35,
                command=lambda: self.change_temperature(device, 1)
            )
            plus_button.pack(side="right", padx=3)

    def update_device_buttons(self, device):

        buttons = self.device_buttons.get(device.device_id)

        if not buttons:
            return

        status = self.device_service.get_status(device)

        if isinstance(device, Switchable):

            if status.startswith("ON"):
                buttons["on"].configure(state="disabled")
                buttons["off"].configure(state="normal")
            else:
                buttons["on"].configure(state="normal")
                buttons["off"].configure(state="disabled")

        if isinstance(device, Openable):

            if status == "OPEN":
                buttons["open"].configure(state="disabled")
                buttons["close"].configure(state="normal")
            else:
                buttons["open"].configure(state="normal")
                buttons["close"].configure(state="disabled")
    
    # --------------------------------------------------
    # REFRESH DASHBOARD
    # --------------------------------------------------

    def refresh_dashboard(self):

        # Remove the old dashboard content
        self.content.destroy()

        # Create it again with the current device states
        self.create_dashboard_content()

    # --------------------------------------------------
    # SIDEBAR DASHBOARD BUTTON
    # --------------------------------------------------

    def show_dashboard(self):

        self.refresh_dashboard()

    def get_status_color(self, device, status_text):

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

            elif status_text.startswith("ON"):
                if temperature <= 6:
                    return "blue"
                elif temperature >= 7 and temperature <= 14:
                    return "orange"
                else:
                    return "red"

                return "gray"

        if isinstance(device, TemperatureSensor):

            temperature = device.get_temperature()

            if temperature <= 15:
                return "blue"
            elif temperature >= 16 and temperature <= 25:
                return "orange"
            else:
                return "red"

        return "gray"
    
    # --------------------------------------------------
    # DEVICE ACTIONS
    # --------------------------------------------------

    def update_device_status(self, device):

        status_text = self.device_service.get_status(device)

        status_label = self.device_status_labels[
            device.device_id
        ]

        status_color = self.get_status_color(
            device,
            status_text
        )

        status_label.configure(
            text=f"●  {status_text}",
            text_color=status_color
        )

        self.update_device_buttons(device)
    
    def turn_on(self, device):
        
        self.device_service.turn_on(device)
    
        self.update_device_status(device)
    
    def turn_off(self, device):
        
        self.device_service.turn_off(device)
    
        self.update_device_status(device)
     
    def open(self, device):
    
        self.device_service.open(device)
    
        self.update_device_status(device)
    
    def close(self, device):
    
        self.device_service.close(device)
    
        self.update_device_status(device)

    def change_temperature(self, device, amount):

        new_temperature = device.temperature + amount

        self.device_service.set_temperature(
            device,
            new_temperature
        )

        self.update_device_status(device)