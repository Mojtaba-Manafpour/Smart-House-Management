import customtkinter as ctk

import customtkinter as ctk

from domain.interfaces.switchable import Switchable
from domain.interfaces.openable import Openable
from domain.interfaces.temperature_controllable import TemperatureControllable

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Dashboard:

    def __init__(self, house_service, device_service):

        self.house_service = house_service
        self.device_service = device_service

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
            text="🏠\nSMART HOUSE",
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
            text="🏠  Dashboard",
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
            text="👤  Users",
            height=45,
            anchor="w"
        )

        users_button.pack(
            fill="x",
            padx=20,
            pady=5
        )

        settings_button = ctk.CTkButton(
            self.sidebar,
            text="⚙  Settings",
            height=45,
            anchor="w"
        )

        settings_button.pack(
            fill="x",
            padx=20,
            pady=5
        )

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

        title = ctk.CTkLabel(
            self.header,
            text=self.house_service.house.name,
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        title.pack(side="left")

        status = ctk.CTkLabel(
            self.header,
            text="●  System Online",
            font=ctk.CTkFont(size=15)
        )

        status.pack(side="right")

        self.create_dashboard_content()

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

        title = ctk.CTkLabel(
            self.content,
            text="Rooms",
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

        for room in self.house_service.get_rooms():

            room_card = ctk.CTkFrame(
                self.content
            )

            room_card.pack(
                fill="x",
                padx=5,
                pady=8
            )

            room_title = ctk.CTkLabel(
                room_card,
                text=f"🏠  {room.name}",
                font=ctk.CTkFont(
                    size=19,
                    weight="bold"
                )
            )

            room_title.pack(
                anchor="w",
                padx=20,
                pady=(15, 10)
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

    # --------------------------------------------------
    # DEVICE CARD
    # --------------------------------------------------

    def create_device_card(self, parent, device):

        card = ctk.CTkFrame(
            parent,
            corner_radius=10
        )

        card.pack(
            fill="x",
            padx=15,
            pady=5
        )

        # ---------------------------------------------
        # Device icon
        # ---------------------------------------------

        if "Light" in device.name:
            icon = "💡"
        elif "Door" in device.name:
            icon = "🚪"
        elif "Temperature" in device.name:
            icon = "🌡"
        elif "Fridge" in device.name:
            icon = "❄"
        else:
            icon = "⚙"

        icon_label = ctk.CTkLabel(
            card,
            text=icon,
            font=ctk.CTkFont(size=24)
        )

        icon_label.pack(
            side="left",
            padx=(15, 5),
            pady=15
        )

        # ---------------------------------------------
        # Device name
        # ---------------------------------------------

        name = ctk.CTkLabel(
            card,
            text=device.name,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            )
        )

        name.pack(
            side="left",
            padx=10
        )

        # ---------------------------------------------
        # Status
        # ---------------------------------------------

        status_text = self.device_service.get_status(device)

        status_color = self.get_status_color(
            device,
            status_text
        )

        self.device_status_labels[device.device_id] = ctk.CTkLabel(
            card,
            text=f"●  {status_text}",
            font=ctk.CTkFont(
            size=14,
            weight="bold"
            ),
        text_color=status_color
        )

        self.device_status_labels[device.device_id].pack(
        side="left",
        padx=20
        )

        # ---------------------------------------------
        # Controls
        # ---------------------------------------------

        self.create_device_buttons(
            card,
            device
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

        # ---------------------------------------------
        # Openable devices
        # ---------------------------------------------

        if isinstance(device, Openable):

            open_button = ctk.CTkButton(
                parent,
                text="OPEN",
                width=80,
                command=lambda: self.open(device)
            )

            open_button.pack(
                side="right",
                padx=5
            )

            close_button = ctk.CTkButton(
                parent,
                text="CLOSE",
                width=80,
                command=lambda: self.close(device)
            )

            close_button.pack(
                side="right",
                padx=5
            )

        # ---------------------------------------------
        # Temperature controllable devices
        # ---------------------------------------------

        if isinstance(device, TemperatureControllable):
        
            minus_button = ctk.CTkButton(
                parent,
                text="−",
                width=35,
                command=lambda: self.change_temperature(device, -1)
            )
    
            minus_button.pack(
                side="right",
                padx=3
            )
    
            plus_button = ctk.CTkButton(
                parent,
                text="+",
                width=35,
                command=lambda: self.change_temperature(device, 1)
            )
    
            plus_button.pack(
                side="right",
                padx=3
            )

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

        if "Light" in device.name:
            if status_text == "ON":
                return "yellow"
            return "gray"

        if "Door" in device.name:
            if status_text == "OPEN":
                return "green"
            return "red"

        if "Fridge" in device.name:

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

        if "Temperature" in device.name:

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