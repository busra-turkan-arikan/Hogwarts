
import random


# ==========================================
# HOGWARTS ADVENTURE
# PART 1: CHARACTER CREATION AND INITIAL SETTINGS
# ==========================================


# ------------------------------------------
# 1. CHARACTER NAME
# ------------------------------------------

print("==========================================")
print("          HOGWARTS ADVENTURE")
print("==========================================")

print("\nWelcome to Hogwarts!")

name = input("\nEnter your character's name: ")

# If the player does not enter a name,
# the default name will be Harry Potter.

if name.strip() == "":
    name = "Harry Potter"

print("\nWelcome,", name, "!")


# ------------------------------------------
# 2. SORTING HAT - HOUSE SELECTION
# ------------------------------------------

print("\n==========================================")
print("             SORTING HAT")
print("==========================================")

print("\nThe Sorting Hat will choose your Hogwarts house.")

print("\nThere are four Hogwarts houses:")
print("1. Gryffindor")
print("2. Ravenclaw")
print("3. Slytherin")
print("4. Hufflepuff")

# Randomly select one of the four houses.

houses = [
    "Gryffindor",
    "Ravenclaw",
    "Slytherin",
    "Hufflepuff"
]

house = random.choice(houses)

print("\nThe Sorting Hat is thinking...")
print("The Sorting Hat has made its decision!")

print("\nCongratulations,", name, "!")
print("Your Hogwarts house is:", house)


# ------------------------------------------
# 3. CHARACTER ATTRIBUTES
# ------------------------------------------

print("\n==========================================")
print("          CHARACTER ATTRIBUTES")
print("==========================================")

# Each house has its own special attribute.

house_attributes = {
    "Gryffindor": "Valor",
    "Ravenclaw": "Wisdom",
    "Slytherin": "Persuasion",
    "Hufflepuff": "Insight"
}

# Initial attribute values.
# The project description does not specify
# separate base points, so the attributes
# start at zero.

stats = {
    "Valor": 0,
    "Wisdom": 0,
    "Persuasion": 0,
    "Insight": 0,
    "Reflex": 0
}

# Find the special attribute of the selected house.

special_attribute = house_attributes[house]

# The selected house attribute receives +3 points.
# The other three house attributes receive +1 point.

for attribute in stats:

    if attribute == "Reflex":
        continue

    elif attribute == special_attribute:
        stats[attribute] += 3

    else:
        stats[attribute] += 1


print("\nYour house bonus has been applied!")

print("\nYour character's attributes are:")

for attribute in stats:
    print(attribute, ":", stats[attribute])


# ------------------------------------------
# 4. QUIDDITCH SELECTION
# ------------------------------------------

print("\n==========================================")
print("          QUIDDITCH SELECTION")
print("==========================================")

print("\nWould you like to join the Quidditch team?")

while True:

    quidditch_answer = input("Enter Yes or No: ")

    quidditch_answer = quidditch_answer.strip().lower()

    if quidditch_answer == "yes":

        stats["Reflex"] += 3

        quidditch = True

        print("\nYou joined the Quidditch team!")
        print("You received +3 Reflex points!")

        break

    elif quidditch_answer == "no":

        quidditch = False

        print("\nYou decided not to join the Quidditch team.")
        print("Your Reflex points remain unchanged.")

        break

    else:

        print("Invalid answer. Please enter Yes or No.")


# ------------------------------------------
# 5. INITIAL HEALTH
# ------------------------------------------

print("\n==========================================")
print("          INITIAL HEALTH")
print("==========================================")

# Starting health is 20.
# Maximum health cannot exceed 20.

health = 20
max_health = 20

print("\nYour starting Health:", health)
print("Your maximum Health:", max_health)


# ------------------------------------------
# 6. INITIAL INVENTORY
# ------------------------------------------

print("\n==========================================")
print("          INITIAL INVENTORY")
print("==========================================")

# The player starts with one Healing Potion.

inventory = ["Wiggenweld Potion"]

print("\nYou received one Healing Potion!")
print("Your inventory contains:")

for item in inventory:
    print("-", item)


# ------------------------------------------
# 7. HEALING POTION FUNCTION
# ------------------------------------------

# A Healing Potion restores 5 Health points.
# Health cannot exceed the maximum value of 20.
# The potion is removed from the inventory
# after it is used.

def use_healing_potion(character):

    if "Wiggenweld Potion" in character["Inventory"]:

        if character["Health"] < character["Max Health"]:

            character["Health"] += 5

            if character["Health"] > character["Max Health"]:
                character["Health"] = character["Max Health"]

            character["Inventory"].remove("Wiggenweld Potion")

            print("\nYou used a Healing Potion!")
            print("Your Health is now:", character["Health"])

        else:

            print("\nYour Health is already full!")

    else:

        print("\nYou do not have a Healing Potion!")


# ------------------------------------------
# 8. CHARACTER DICTIONARY
# ------------------------------------------

# Store all character information in a dictionary.

character = {

    "Name": name,

    "House": house,

    "Stats": stats,

    "Health": health,

    "Max Health": max_health,

    "Inventory": inventory,

    "Quidditch": quidditch

}


# ------------------------------------------
# 9. FINAL CHARACTER INFORMATION
# ------------------------------------------

print("\n==========================================")
print("          YOUR CHARACTER")
print("==========================================")

print("\nCharacter Name:", character["Name"])

print("Hogwarts House:", character["House"])

print("Health:", character["Health"], "/", character["Max Health"])

print("Quidditch Team:", character["Quidditch"])


# Display all character attributes.

print("\n---------- CHARACTER STATS ----------")

for attribute in character["Stats"]:

    print(attribute, ":", character["Stats"][attribute])


# Display inventory items.

print("\n---------- INVENTORY ----------")

if len(character["Inventory"]) > 0:

    for item in character["Inventory"]:
        print("-", item)

else:

    print("Your inventory is empty.")


# ------------------------------------------
# 10. CHARACTER CREATION COMPLETED
# ------------------------------------------

print("\n==========================================")
print("       CHARACTER CREATION COMPLETED")
print("==========================================")

print("\nYour Hogwarts adventure is ready to begin!")

print("Good luck,", character["Name"], "!")

print("==========================================")
