import customtkinter as ctk
from PIL import Image


class IconManager:

    def __init__(self):
        self.house = self.load_icon(
            "assets/house.png",
            (30, 30)
        )

        self.dashboard = self.load_icon(
            "assets/dashboard.png",
            (24, 24)
        )

        self.user = self.load_icon(
            "assets/user.png",
            (24, 24)
        )

        self.light = self.load_icon(
            "assets/light.png",
            (40, 40)
        )

        self.door = self.load_icon(
            "assets/door.png",
            (40, 40)
        )

        self.temperature = self.load_icon(
            "assets/temperature.png",
            (40, 40)
        )

        self.fridge = self.load_icon(
            "assets/fridge.png",
            (40, 40)
        )

        self.default = self.load_icon(
            "assets/default.png",
            (40, 40)
        )

        self.living = self.load_icon(
            "assets/living.png",
            (40, 40)
        )

        self.kitchen = self.load_icon(
            "assets/kitchen.png",
            (40, 40)
        )

        self.bedroom = self.load_icon(
            "assets/bedroom.png",
            (40, 40)
        )

        self.room = self.load_icon(
            "assets/room.png",
            (40, 40)
        )

    def load_icon(self, path, size):
        return ctk.CTkImage(
            light_image=Image.open(path),
            size=size
        )

    def get_room_icon(self, room_name):
    
        room_name = room_name.lower()
    
        if "bedroom" in room_name:
            return self.bedroom
    
        if "kitchen" in room_name:
            return self.kitchen
    
        if "living room" in room_name:
            return self.living
    
        return self.room