class UserService:

    def __init__(self, house):
        self.house = house

    def get_users(self):
        return self.house.users

    def get_user(self, user_id):
        for user in self.house.users:
            if user.user_id == user_id:
                return user

        raise ValueError(f"User with ID {user_id} was not found.")

    def add_user(self, user):
        self.house.add_user(user)

    def remove_user(self, user):
        self.house.remove_user(user)