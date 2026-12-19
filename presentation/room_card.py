import customtkinter as ctk


class RoomCard:

    def __init__(
        self,
        parent,
        room,
        icons,
        create_device_card,
        on_remove,
        on_add_device
    ):
        self.parent = parent
        self.room = room
        self.icons = icons
        self.create_device_card = create_device_card
        self.on_remove = on_remove
        self.on_add_device = on_add_device

    def show(self):
    
        room_card = ctk.CTkFrame(
            self.parent
        )
    
        room_card.pack(
            fill="x",
            padx=5,
            pady=8
        )
    
        self.create_header(room_card)
        self.create_devices(room_card)
    
        return room_card

    def create_header(self, room_card):

        room_header = ctk.CTkFrame(
            room_card,
            fg_color="transparent"
        )

        room_header.pack(
            fill="x",
            padx=20,
            pady=(15, 10)
        )

        room_icon = self.icons.get_room_icon(
            self.room.name
        )

        room_title = ctk.CTkLabel(
            room_header,
            text=self.room.name,
            image=room_icon,
            compound="left",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        room_title.pack(
            side="left"
        )

        remove_button = ctk.CTkButton(
            room_header,
            text="Remove Room",
            width=110,
            height=30,
            fg_color="#8B3A3A",
            hover_color="#A94442",
            command=lambda: self.on_remove(self.room)
        )

        remove_button.pack(
            side="right"
        )

        add_device_button = ctk.CTkButton(
            room_header,
            text="+  Add Device",
            width=110,
            height=30,
            command=lambda: self.on_add_device(self.room)
        )

        add_device_button.pack(
            side="right",
            padx=(0, 5)
        )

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

    def create_devices(self, room_card):

        if not self.room.devices:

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

            return

        for device in self.room.devices:

            self.create_device_card(
                room_card,
                device
            )