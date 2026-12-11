import random

# Room data and objects
rooms = [
    {
        "name": "Great Hall",
        "objects": [
            {"name": "Long House Table", "item": "Potion", "searched": False},
            {"name": "Enchanted Ceiling Candles", "item": None, "searched": False},
            {"name": "House Points Hourglass", "item": "Galleon", "searched": False},
            {"name": "Staff Podium", "item": None, "searched": False},
            {"name": "Hogwarts Banner", "item": None, "searched": False},
        ],
    },
    {
        "name": "Potions Dungeon",
        "objects": [
            {"name": "Stone Cauldron", "item": "Potion", "searched": False},
            {"name": "Snape's Parchment Note", "item": "Snape's Note", "searched": False},
            {"name": "Gillyweed Jar", "item": None, "searched": False},
            {"name": "Brewing Table", "item": None, "searched": False},
            {"name": "Cold Wall Torch", "item": None, "searched": False},
        ],
    },
    {
        "name": "Forbidden Corridor",
        "objects": [
            {"name": "Locked Iron Chest", "item": "Potion", "searched": False},
            {"name": "Cracked Gargoyle Statue", "item": "Dumbledore's Note", "searched": False},
            {"name": "Loose Stone Tile", "item": "Galleon", "searched": False},
            {"name": "Dusty Trunk", "item": None, "searched": False},
            {"name": "Dark Alcove", "item": None, "searched": False},
        ],
    },
]


# Health update
def lose_health(hero, amount):
    hero["health"] -= amount
    if hero["health"] < 0:
        hero["health"] = 0
    print(f"You lose {amount} health. Current health: {hero['health']}")


# Attribute check (Dice (20) + stat >= 12)
def stat_check(hero, stat_name, success_msg, fail_msg, reward_item=None, fail_hp=0):
    roll = random.randint(1, 20)
    total = roll + hero[stat_name]
    print(f"Roll: {roll} + {stat_name} ({hero[stat_name]}) = {total}")

    if total >= 12:
        print(success_msg)
        if reward_item is not None:
            hero["inventory"].append(reward_item)
    else:
        print(fail_msg)
        if fail_hp > 0:
            lose_health(hero, fail_hp)


# Object search with Insight
def search_object(hero, room):
    objects = room["objects"]

    print("\nObjects in this room:")
    num = 1
    for obj in objects:
        print(f"{num}. {obj['name']}")
        num += 1

    # Input validation
    choice = input("Choose an object number: ").strip()
    if not choice.isdigit():
        print("Please enter a valid number.")
        return False

    index = int(choice) - 1
    if index < 0 or index >= len(objects):
        print("That object does not exist.")
        return False

    obj = objects[index]

    if obj["searched"]:
        print("You have already searched this object.")
        return False

    # Search roll
    obj["searched"] = True
    roll = random.randint(1, 20)
    total = roll + hero["Insight"]
    print(f"Roll: {roll} + Insight ({hero['Insight']}) = {total}")

    if total >= 12 and obj["item"] is not None:
        hero["inventory"].append(obj["item"])
        print("You found:", obj["item"])
        if obj["item"] == "Snape's Note":
            print("Note reads: 'Beware the corridor ahead, only sharp eyes spot the weak stones.'")
        elif obj["item"] == "Dumbledore's Note":
            print("Note reads: 'Strength and courage will see you past the final guard.'")
    else:
        print("You found nothing.")

    return True


# Room action loop
def room_menu(hero, room):
    searched_count = 0

    while True:
        print("\n1. Search an object")
        print("2. View inventory")
        print("3. Continue")
        print("4. Quit")

        choice = input("Your choice: ").strip()

        if choice == "1":
            if search_object(hero, room):
                searched_count += 1
        elif choice == "2":
            if len(hero["inventory"]) == 0:
                print("Your inventory is empty.")
            else:
                for item in hero["inventory"]:
                    print("-", item)
        elif choice == "3":
            if searched_count == 0:
                print("You must search at least one object before moving on.")
            else:
                return "continue"
        elif choice == "4":
            return "quit"
        else:
            print("Invalid choice.")


# Room story events
def play_room(hero, room):
    name = room["name"]
    print(f"\n--- {name} ---")

    if name == "Great Hall":
        print("\nHagrid greets you near the Great Hall doors.")
        stat_check(
            hero,
            "Persuasion",
            "Hagrid smiles warmly and hands you a Potion!",
            "Hagrid scratches his beard and gives you no Potion.",
            reward_item="Potion",
        )
        print("Hagrid points toward the corridor ahead.")

        if room_menu(hero, room) == "quit":
            return "quit"

        print("\nA fallen stone pillar blocks your way out of the Great Hall.")
        stat_check(
            hero,
            "Valor",
            "With a steady Wingardium Leviosa, you lift the pillar and pass safely!",
            "The pillar slips and hits you as you squeeze past.",
            fail_hp=2,
        )

    elif name == "Potions Dungeon":
        print("\nYou spot a parchment note from Snape beside the cauldrons.")
        stat_check(
            hero,
            "Wisdom",
            "You read Snape's clue carefully and open a small supply box for a Potion!",
            "The writing is tricky; you figure out the path, but get no Potion.",
            reward_item="Potion",
        )

        if room_menu(hero, room) == "quit":
            return "quit"

    elif name == "Forbidden Corridor":
        print("\nYou step into the Forbidden Corridor and see a cracked, uneven floor.")
        stat_check(
            hero,
            "Insight",
            "You spot the weak stones in time and cross safely!",
            "A loose stone gives way under your step!",
            fail_hp=2,
        )

        if room_menu(hero, room) == "quit":
            return "quit"

    return "continue"


# Main room traversal
def explore_rooms(hero, room_list):
    for room in room_list:
        if play_room(hero, room) == "quit":
            return "quit"
    return "finished"