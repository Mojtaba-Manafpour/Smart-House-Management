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

from presentation.icon_manager import IconManager
from presentation.device_card import DeviceCard
from presentation.dialogs import Dialogs


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Dashboard:

    def __init__(self, house_service, device_service, user_service):
        self.house_service = house_service
        self.device_service = device_service
        self.user_service = user_service

        self.icons = IconManager()

        self.app = ctk.CTk()
        self.dialogs = Dialogs(
            parent=self.app,
            house_service=self.house_service,
            on_change=self.refresh_dashboard
        )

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
            image=self.icons.house,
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
            image=self.icons.dashboard,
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
            image=self.icons.user,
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
            image=self.icons.default,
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
                image=self.icons.user,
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
            command=self.dialogs.add_room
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
                room_icon = self.icons.bedroom
            elif "kitchen" in room_name:
                room_icon = self.icons.kitchen
            elif "living room" in room_name:
                room_icon = self.icons.living
            else:
                room_icon = self.icons.room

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
                command=lambda r=room: self.dialogs.add_device(r)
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
    
        card = DeviceCard(
            parent=parent,
            device=device,
            device_service=self.device_service,
            icons=self.icons,
            on_remove=self.remove_device,
            on_status_change=self.update_device_card
        )
    
        return card

    def update_device_card(self, card):

        card.update_status()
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
