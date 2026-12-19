import customtkinter as ctk

from domain.user import User


class UsersView:

    def __init__(
        self,
        parent,
        user_service,
        user_icon,
        on_change
    ):
        self.parent = parent
        self.user_service = user_service
        self.user_icon = user_icon
        self.on_change = on_change

    def show(self):
    
        # Remove the previous Users view
        if hasattr(self, "content") and self.content.winfo_exists():
            self.content.destroy()
    
        self.content = ctk.CTkScrollableFrame(
            self.parent
        )
    
        self.content.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=10
        )
    
        self.create_users_content()

    def create_users_content(self):

        title = ctk.CTkLabel(
            self.content,
            text="Users",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )

        title.pack(
            anchor="w",
            padx=15,
            pady=(10, 5)
        )

        add_button = ctk.CTkButton(
            self.content,
            text="Add User",
            width=120,
            command=self.add_user
        )

        add_button.pack(
            anchor="e",
            padx=15,
            pady=(0, 15)
        )

        for user in self.user_service.get_users():

            self.create_user_card(user)

    def create_user_card(self, user):

        user_card = ctk.CTkFrame(
            self.content,
            corner_radius=12
        )

        user_card.pack(
            fill="x",
            padx=15,
            pady=6
        )

        user_name = ctk.CTkLabel(
            user_card,
            text="",
            image=self.user_icon,
            compound="left"
        )

        user_name.pack(
            side="left",
            padx=(15, 10),
            pady=15
        )

        name_label = ctk.CTkLabel(
            user_card,
            text=user.name,
            font=ctk.CTkFont(
                size=17,
                weight="bold"
            )
        )

        name_label.pack(
            side="left",
            padx=5
        )

        role_label = ctk.CTkLabel(
            user_card,
            text=f"({user.role})",
            font=ctk.CTkFont(
                size=14
            )
        )

        role_label.pack(
            side="left",
            padx=5
        )

        remove_button = ctk.CTkButton(
            user_card,
            text="Remove",
            width=80,
            fg_color="#8B3A3A",
            hover_color="#A94442",
            command=lambda u=user: self.remove_user(u)
        )

        remove_button.pack(
            side="right",
            padx=15
        )

    def add_user(self):

        dialog = ctk.CTkToplevel(
            self.parent
        )

        dialog.title("Add User")
        dialog.geometry("400x350")
        dialog.resizable(False, False)

        title = ctk.CTkLabel(
            dialog,
            text="Add New User",
            font=ctk.CTkFont(
                size=22,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 20)
        )

        name_entry = ctk.CTkEntry(
            dialog,
            width=280,
            placeholder_text="User name"
        )

        name_entry.pack(
            pady=10
        )

        role_menu = ctk.CTkOptionMenu(
            dialog,
            width=280,
            values=[
                "admin",
                "resident"
            ]
        )

        role_menu.set("resident")

        role_menu.pack(
            pady=10
        )

        def save_user():

            name = name_entry.get().strip()

            if not name:
                return

            users = self.user_service.get_users()

            user_id = max(
                [user.user_id for user in users],
                default=0
            ) + 1

            user = User(
                user_id,
                name,
                role_menu.get()
            )

            self.user_service.add_user(user)

            dialog.destroy()

            self.on_change()

        add_button = ctk.CTkButton(
            dialog,
            text="Add User",
            width=120,
            command=save_user
        )

        add_button.pack(
            pady=20
        )

    def remove_user(self, user):

        self.user_service.remove_user(user)

        self.on_change()