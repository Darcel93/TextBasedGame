# Darcel Sanders
# TextBasedGame.py
# Zombie Survival Text Adventure – Build the Distress Flare

def show_instructions():
    """Display the game introduction and available commands."""
    print("Zombie Survival Text Adventure")
    print("Goal: Collect all 8 Distress Flare components before entering the Zombie Nest.")
    print("Commands:")
    print("  go North, go South, go East, go West")
    print("  OR simply type: North, South, East, West")
    print("  get [item name]")
    print("-" * 30)


def show_status(current_room, inventory, rooms):
    """Display the player's current room, inventory, and item in the room."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")

    if "item" in rooms[current_room]:
        print(f"You see a {rooms[current_room]['item']}")

    print("-" * 30)


def main():
    # Room map: 8 rooms, 8 items, villain room has no item
    rooms = {
        "Safehouse": {
            "East": "Abandoned Pharmacy",
            "South": "Garage",
            "item": "Grip Wrap"
        },
        "Abandoned Pharmacy": {
            "West": "Safehouse",
            "East": "Downtown Alley",
            "item": "Heat Pack"
        },
        "Garage": {
            "North": "Safehouse",
            "East": "Hardware Store",
            "item": "Empty Tube"
        },
        "Hardware Store": {
            "West": "Garage",
            "East": "Subway Entrance",
            "item": "Seal Cap"
        },
        "Downtown Alley": {
            "West": "Abandoned Pharmacy",
            "South": "Rooftop Access",
            "item": "Wick Cord"
        },
        "Rooftop Access": {
            "North": "Downtown Alley",
            "item": "Ignition Switch"
        },
        "Subway Entrance": {
            "West": "Hardware Store",
            "East": "Zombie Nest",
            "item": "Red Signal Powder"
        },
        "Zombie Nest": {
            "West": "Subway Entrance"  # Villain room
        }
    }

    # Final 8th item
    rooms["Garage"]["item"] = "Binding Strips"

    required_items = [
        "Grip Wrap",
        "Heat Pack",
        "Binding Strips",
        "Seal Cap",
        "Wick Cord",
        "Ignition Switch",
        "Red Signal Powder",
        "Empty Tube"
    ]

    current_room = "Safehouse"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        # Lose condition
        if current_room == "Zombie Nest":
            print("You entered the Zombie Nest before finishing the flare.")
            print("NOM NOM... GAME OVER!")
            print("Thanks for playing!")
            break

        # Win condition
        if len(inventory) == len(required_items):
            print("Congratulations! You assembled the distress flare and were rescued!")
            print("Thanks for playing!")
            break

        command = input("Enter your move: ").strip()

        # Allow shorthand directions (north, south, east, west)
        if command.lower() in ["north", "south", "east", "west"]:
            command = "go " + command.capitalize()

        # Handle movement
        if command.lower().startswith("go "):
            direction = command[3:].capitalize()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way!")

        # Handle item pickup
        elif command.lower().startswith("get "):
            requested_item = command[4:].strip()

            if "item" in rooms[current_room]:
                room_item = rooms[current_room]["item"]
                if requested_item.lower() == room_item.lower():
                    inventory.append(room_item)
                    del rooms[current_room]["item"]
                    print(f"{room_item} added to inventory!")
                else:
                    print("Can't get that item!")
            else:
                print("Can't get that item!")

        else:
            print("Invalid command.")


if __name__ == "__main__":
    main()


