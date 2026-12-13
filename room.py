class Room:
    def __init__(self, name, north, east, south, west, item, boss, is_princess, description):
        self.name = name
        self.north = north
        self.east = east
        self.south = south
        self.west = west
        self.item = item
        self.boss = boss
        self.is_princess = is_princess
        self.description = description
        

    def print_room_description(self):
        print(self.description)
            
