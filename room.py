class Room:
    def __init__(self, name, north, east, south, west, item, boss, is_princess):
        self.name = name
        self.north = north
        self.east = east
        self.south = south
        self.west = west
        self.item = item
        self.boss = boss
        self.is_princess = is_princess

    def print_room_description(self):
        with open('Rooms.txt') as f:
            room_description = f.read()
            print(room_description)
