
import random


def create_character():
    print("Welcome to Hogwarts!")
    print("--------------------")

    # Character name
    name = input("Enter your character name (press Enter for Harry Potter): ").strip()

    if name == "":
        name = "Harry Potter"

    # Sorting Hat
    houses = ["Gryffindor", "Ravenclaw", "Slytherin", "Hufflepuff"]

    roll = random.randint(1, 4)
    house = houses[roll - 1]

    print("\nThe Sorting Hat has chosen your house!")
    print("Your house is:", house)

    # Character attributes
    stats = {
        "Valor": 1,
        "Wisdom": 1,
        "Persuasion": 1,
        "Insight": 1,
        "Reflex": 1
    }

    house_stats = {
        "Gryffindor": "Valor",
        "Ravenclaw": "Wisdom",
        "Slytherin": "Persuasion",
        "Hufflepuff": "Insight"
    }

    stats[house_stats[house]] = 3

    # Quidditch selection
    while True:
        answer = input(
            "\nDo you want to join the Quidditch team? (yes/no): "
        ).lower().strip()

        if answer == "yes":
            stats["Reflex"] = 3
            print("You joined the Quidditch team!")
            break

        elif answer == "no":
            print("You decided not to join the team.")
            break

        else:
            print("Please enter yes or no.")

    # Create character
    hero = {
        "name": name,
        "house": house,
        "health": 20,
        "inventory": []
    }

    hero.update(stats)

    # Display character information
    print("\n===== CHARACTER INFORMATION =====")
    print("Name:", hero["name"])
    print("House:", hero["house"])
    print("Health:", hero["health"])

    print("\nCharacter Attributes:")

    for stat in stats:
        print(stat + ":", hero[stat])

    print("\nInventory:", hero["inventory"])
    print("\nYour adventure is about to begin!")

    return hero


if __name__ == "__main__":
    create_character()


