class House:

    def __init__(self, house_id, name):
        self.house_id = house_id
        self.name = name
        self.rooms = []
        self.users = []

    def add_room(self, room):
        self.rooms.append(room)

    def remove_room(self, room):
        self.rooms.remove(room)

    def add_user(self, user):
        self.users.append(user)

    def remove_user(self, user):
        self.users.remove(user)