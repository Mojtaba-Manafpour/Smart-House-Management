import customtkinter as ctk

from domain.interfaces.switchable import Switchable
from domain.interfaces.openable import Openable
from domain.interfaces.temperature_controllable import TemperatureControllable

from domain.devices.light import Light
from domain.devices.door import Door
from domain.devices.temperature import TemperatureSensor
from domain.devices.fridge import Fridge


class DeviceCard:

    def __init__(
        self,
        parent,
        device,
        device_service,
        icons,
        on_remove,
        on_status_change
    ):
        self.parent = parent
        self.device = device
        self.device_service = device_service
        self.icons = icons
        self.on_remove = on_remove
        self.on_status_change = on_status_change

        self.buttons = {}

        self.create_card()

    def create_card(self):

        card = ctk.CTkFrame(
            self.parent,
            corner_radius=12
        )

        card.pack(
            fill="x",
            padx=15,
            pady=6
        )

        icon = self.get_icon()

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
            text=self.device.name,
            font=ctk.CTkFont(
                size=16,
                weight="bold"
            )
        )

        name.pack(anchor="w")

        status_text = self.device_service.get_status(
            self.device
        )

        status_color = self.get_status_color(
            status_text
        )

        self.status_label = ctk.CTkLabel(
            info_frame,
            text=f"●  {status_text}",
            font=ctk.CTkFont(
                size=14,
                weight="bold"
            ),
            text_color=status_color
        )

        self.status_label.pack(
            anchor="w",
            pady=(3, 0)
        )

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

        controls_frame = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        controls_frame.pack(
            side="right",
            padx=(5, 15),
            pady=10
        )

        self.create_buttons(controls_frame)

        remove_button = ctk.CTkButton(
            controls_frame,
            text="Remove",
            width=75,
            height=30,
            fg_color="#8B3A3A",
            hover_color="#A94442",
            command=self.remove
        )

        remove_button.pack(
            side="right",
            padx=5
        )

        self.update_buttons()

    def get_icon(self):

        if isinstance(self.device, Light):
            return self.icons.light

        if isinstance(self.device, Door):
            return self.icons.door

        if isinstance(self.device, TemperatureSensor):
            return self.icons.temperature

        if isinstance(self.device, Fridge):
            return self.icons.fridge

        return self.icons.default

    def create_buttons(self, parent):

        if isinstance(self.device, Switchable):

            on_button = ctk.CTkButton(
                parent,
                text="ON",
                width=70,
                command=self.turn_on
            )

            on_button.pack(
                side="right",
                padx=5
            )

            off_button = ctk.CTkButton(
                parent,
                text="OFF",
                width=70,
                command=self.turn_off
            )

            off_button.pack(
                side="right",
                padx=5
            )

            self.buttons["on"] = on_button
            self.buttons["off"] = off_button

        if isinstance(self.device, Openable):

            open_button = ctk.CTkButton(
                parent,
                text="OPEN",
                width=80,
                command=self.open
            )

            open_button.pack(
                side="right",
                padx=5
            )

            close_button = ctk.CTkButton(
                parent,
                text="CLOSE",
                width=80,
                command=self.close
            )

            close_button.pack(
                side="right",
                padx=5
            )

            self.buttons["open"] = open_button
            self.buttons["close"] = close_button

        if isinstance(
            self.device,
            TemperatureControllable
        ):

            minus_button = ctk.CTkButton(
                parent,
                text="−",
                width=35,
                command=lambda: self.change_temperature(-1)
            )

            minus_button.pack(
                side="right",
                padx=3
            )

            plus_button = ctk.CTkButton(
                parent,
                text="+",
                width=35,
                command=lambda: self.change_temperature(1)
            )

            plus_button.pack(
                side="right",
                padx=3
            )

    def update_buttons(self):

        status = self.device_service.get_status(
            self.device
        )

        if isinstance(self.device, Switchable):

            if status.startswith("ON"):
                self.buttons["on"].configure(
                    state="disabled"
                )
                self.buttons["off"].configure(
                    state="normal"
                )
            else:
                self.buttons["on"].configure(
                    state="normal"
                )
                self.buttons["off"].configure(
                    state="disabled"
                )

        if isinstance(self.device, Openable):

            if status == "OPEN":
                self.buttons["open"].configure(
                    state="disabled"
                )
                self.buttons["close"].configure(
                    state="normal"
                )
            else:
                self.buttons["open"].configure(
                    state="normal"
                )
                self.buttons["close"].configure(
                    state="disabled"
                )

    def update_status(self):

        status_text = self.device_service.get_status(
            self.device
        )

        status_color = self.get_status_color(
            status_text
        )

        self.status_label.configure(
            text=f"●  {status_text}",
            text_color=status_color
        )

        self.update_buttons()

    def get_status_color(self, status_text):

        if isinstance(self.device, Light):

            if status_text == "ON":
                return "yellow"

            return "gray"

        if isinstance(self.device, Door):

            if status_text == "OPEN":
                return "green"

            return "red"

        if isinstance(self.device, Fridge):

            temperature = self.device.temperature

            if status_text.startswith("OFF"):
                return "gray"

            if temperature <= 6:
                return "blue"

            if temperature <= 14:
                return "orange"

            return "red"

        if isinstance(self.device, TemperatureSensor):

            temperature = self.device.get_temperature()

            if temperature <= 15:
                return "blue"

            if temperature <= 25:
                return "orange"

            return "red"

        return "gray"

    def turn_on(self):

        self.device_service.turn_on(
            self.device
        )

        self.on_status_change(self)

    def turn_off(self):

        self.device_service.turn_off(
            self.device
        )

        self.on_status_change(self)

    def open(self):

        self.device_service.open(
            self.device
        )

        self.on_status_change(self)

    def close(self):

        self.device_service.close(
            self.device
        )

        self.on_status_change(self)

    def change_temperature(self, amount):

        new_temperature = (
            self.device.temperature + amount
        )

        self.device_service.set_temperature(
            self.device,
            new_temperature
        )

        self.on_status_change(self)

    def remove(self):

        self.on_remove(self.device)