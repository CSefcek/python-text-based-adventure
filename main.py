import sys
import room
import player

ITEMS = ['golden egg', 'magic shield', 'treasure', 'dagger', 'scroll']

VALID_COMMANDS = [
    'MOVE NORTH', 'MOVE EAST', 'MOVE SOUTH', 'MOVE WEST',
    'PICK GOLDEN EGG', 'PICK MAGIC SHIELD', 'PICK TREASURE', 'PICK DAGGER', 'PICK SCROLL',
    'DROP GOLDEN EGG', 'DROP MAGIC SHIELD', 'DROP TREASURE', 'DROP DAGGER', 'DROP SCROLL',
    'EXIT',
    'ATTACK MEDUSA', 'ATTACK MR. DRACULA',
    'LOOK'
    ]

def ask_for_input():
    action = input('What do you want to do now? \n').upper().strip()
    return action          

with open('Start.txt') as prologue_file:
    prologue = prologue_file.read()

def load_room_descriptions():
    with open('Rooms.txt') as f:
        line_counter = 0
        room_descriptions = {}
        for line in f:
            line_counter += 1
            room_name = f"room {line_counter}"
            room_descriptions[room_name] = line.rstrip()
        return room_descriptions

room_descriptions = load_room_descriptions()

# room instantiation
room1 = room.Room('room 1', 'wall', 'room 2', 'room 4', 'exit', None, None, False, room_descriptions['room 1'])
room2 = room.Room('room 2', 'wall', 'room 3', 'room 5', 'room 1', 'golden egg', None, False, room_descriptions['room 2'])
room3 = room.Room('room 3', 'wall', 'wall', 'wall', 'room 2', 'magic shield', None, False, room_descriptions['room 3'])
room4 = room.Room('room 4', 'room 1', 'wall', 'wall', 'wall', 'treasure', None, False, room_descriptions['room 4'])
room5 = room.Room('room 5', 'room 2', 'room 6', 'secret pathway', 'wall', None, 'Medusa', False, room_descriptions['room 5'])
room6 = room.Room('room 6', 'wall', 'wall', 'secret pathway', 'room 5', None, 'Mr. Dracula', False, room_descriptions['room 6'])
room7 = room.Room('room 7', 'wall', 'room 8', 'wall', 'wall', 'dagger', None, False, room_descriptions['room 7'])
room8 = room.Room('room 8', 'room 5', 'wall', 'wall', 'room 7', 'scroll', None, False, room_descriptions['room 8'])
room9 = room.Room('room 9', 'room 6', 'wall', 'wall', 'wall', None, None, True, room_descriptions['room 9'])

map = [
    [room1, room2, room3],
    [room4, room5, room6],
    [room7, room8, room9]
]

row = 0
position = 0
max_position_per_row =  3
max_row = 3

print()
print()
print('            ************************************')
print('            *                                  *')
print('            *         Il Castello Oscuro       *')
print('            *                                  *')
print('            ************************************')
print()
print()
print(prologue)
print()
print()

running = True
current_room = map[row][position]           

current_room.print_room_description()

while running:
    action = ask_for_input()
    if action == "QUIT":
        sys.exit()

    if action in VALID_COMMANDS:
        print('Valid command!')
        if action == 'MOVE EAST' and current_room.east != 'wall':
            if position < max_position_per_row:
                position += 1
                current_room = map[row][position]
                print(f'you moved east and you are in {current_room.name}')
                current_room.print_room_description()
                continue
        elif action == 'MOVE WEST' and current_room.west != 'wall':
            if position > 0:
                position -= 1
                current_room = map[row][position]
                print(f"you moved west and you are in {current_room.name}")
                current_room.print_room_description()
                continue
            elif position == 0:
                current_room = "exit"
                print("EXIT")
                sys.exit()
        elif action == 'MOVE NORTH' and current_room.north != 'wall':
            if row > 0:
                row -= 1
                current_room = map[row][position]
                print(f'you moved north and you are in {current_room.name}')
                current_room.print_room_description()
                continue
        elif action == 'MOVE SOUTH' and current_room.south != 'wall':
            if row < max_row:
                row += 1
                current_room = map[row][position]
                print(f'you moved south and you are in {current_room.name}')
                current_room.print_room_description()
                continue
        else:
            print('You hit a wall! Try again!')
            print(f'you are still in {current_room.name}')

    else:
        print('Invalid command. Try again!')
        print(f'you are still in {current_room.name}')




"""
The user should input all moves as text commands. Valid commands are MOVE, PICK, DROP, EXIT, ATTACK, LOOK

The MOVE command should take the direction in which the user wants to move as the second parameter.
The directions can be NORTH, SOUTH, EAST or WEST. For example, on entering the MOVE EAST command in room 1, 
the user should move to the room 2.

If there is a wall on the side, a message should be displayed telling the user that the move is not possible.
For example, MOVE EAST is an invalid command.

Whenever the user moves to the new room, a one line description of the room should be displayed.
The description of all the rooms should be present in a file called Rooms.txt which should be read at the beginning of the program 
and stored in memory.

After the room description, all the possible exits from the room should be displayed.

If there are any items in the room, they should be displayed after the exit path list. There cannot be more than 5 items in a room.

If there is a monster in the room, its name should be displayed after the item list. 
A room can contain at the most one monster. e.g. if a user enters a room with a door to east and west, 
the dagger and Medusa (alive), the description will be.

The PICK command should accept the object to be picked as the second parameter. e.g. In the above example, 
if the user type the command PICK DAGGER, it should remove the dagger from the room, 
add the dagger to the user’s bag and display a message on the screen. 
Something that is not in the room should not be allowed to be picked.

The DROP command should also accept the object to be dropped from the user’s bag into the current room.

The EXIT command should exit the program.

The ATTACK command should attack the monster in the room (if there is one). 
If the weapon that the monster can be killed with is in the bag, the monster should die. 
Other wise it should kill the user. In case of a death by the hands of monster, 
the game should end after displaying all the text in a file called EndDead.txt on the screen.

A monster’s death should create a link between two rooms and its body should remain on the floor. 
Medusa is guarding the link between room 5 and room 8. Dracula is guarding the link between room 6 and room 9.

The LOOK command should print out the description of the room including all the items and doors in the room.

If the user exits the castle after rescuing the princess, the text in a file called EndWin.txt should be displayed and the game should end.

If the user exits the castle without rescuing the princess, the text in a file called EndLose.txt 
should be displayed and the game should end.
"""