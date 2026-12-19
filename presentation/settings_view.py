import customtkinter as ctk


class SettingsView:

    def __init__(
        self,
        parent,
        house_service,
        on_house_name_change
    ):
        self.parent = parent
        self.house_service = house_service
        self.on_house_name_change = on_house_name_change

    def show(self):

        self.content = ctk.CTkScrollableFrame(
            self.parent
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

        # -----------------------------
        # Appearance
        # -----------------------------

        appearance_card = ctk.CTkFrame(
            self.content,
            corner_radius=10
        )

        appearance_card.pack(
            fill="x",
            padx=5,
            pady=6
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

        # -----------------------------
        # House Name
        # -----------------------------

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

    def change_appearance(self, mode):

        ctk.set_appearance_mode(mode)

    def change_house_name(self, name):

        name = name.strip()

        if not name:
            return

        self.house_service.house.name = name

        self.on_house_name_change()