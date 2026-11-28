class Room:
    def __init__(self, north, east, south, west, item, boss, is_princess):
        self.north = north
        self.east = east
        self.south = south
        self.west = west
        self.item = item
        self.boss = boss
        self.exit = exit

    def print_room_description(self):
        with open('Rooms.txt') as f:
            room_description = f.read()
            print(room_description)
