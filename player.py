
import random


# =====================================================
#              HOGWARTS ADVENTURE
#       CHARACTER CREATION & INITIAL SETTINGS
# =====================================================


# -----------------------------------------------------
# 1. CHARACTER NAME
# -----------------------------------------------------

print("\n" + "=" * 55)
print("              WELCOME TO HOGWARTS")
print("=" * 55)

print("\nYour magical adventure is about to begin!")

name = input("\nEnter your character's name: ")

# If the player leaves the name empty,
# the default name will be Harry Potter.

if name.strip() == "":
    name = "Harry Potter"

print("\nWelcome,", name + "!")


# -----------------------------------------------------
# 2. SORTING HAT - HOUSE SELECTION
# -----------------------------------------------------

print("\n" + "=" * 55)
print("                  SORTING HAT")
print("=" * 55)

print("\nThe Sorting Hat is choosing your Hogwarts house...")

houses = ["Gryffindor", "Ravenclaw",
          "Slytherin", "Hufflepuff"]

# The Sorting Hat rolls a random number from 1 to 4.

dice = random.randint(1, 4)

house = houses[dice - 1]

print("\nThe Sorting Hat has made its decision!")
print("Your house is:", house.upper())


# -----------------------------------------------------
# 3. CHARACTER ATTRIBUTES AND HOUSE BONUSES
# -----------------------------------------------------

print("\n" + "=" * 55)
print("             CHARACTER ATTRIBUTES")
print("=" * 55)

# Each Hogwarts house has a special attribute.

house_attributes = {
    "Gryffindor": "Valor",
    "Ravenclaw": "Wisdom",
    "Slytherin": "Persuasion",
    "Hufflepuff": "Insight"
}

# Initial character attribute values.

stats = {
    "Valor": 0,
    "Wisdom": 0,
    "Persuasion": 0,
    "Insight": 0,
    "Reflex": 1
}

# Find the special attribute of the selected house.

special_attribute = house_attributes[house]

# The selected house receives +3 points.
# The other three house attributes receive +1 point.

for attribute in stats:

    if attribute == "Reflex":
        continue

    elif attribute == special_attribute:
        stats[attribute] += 3

    else:
        stats[attribute] += 1

print("\nYour house bonus has been applied!")

print("\nYour character's attributes:")

for attribute, points in stats.items():
    print(attribute, ":", points)


# -----------------------------------------------------
# 4. QUIDDITCH TEAM SELECTION
# -----------------------------------------------------

print("\n" + "=" * 55)
print("              QUIDDITCH SELECTION")
print("=" * 55)

print("\nWould you like to join the Quidditch team?")

while True:

    answer = input("Enter Yes or No: ").strip().lower()

    if answer == "yes":

        stats["Reflex"] += 3

        quidditch = True

        print("\nCongratulations!")
        print("You joined the Quidditch team!")
        print("Your Reflex increased by 3 points.")

        break

    elif answer == "no":

        quidditch = False

        print("\nYou decided not to join Quidditch.")
        print("Your Reflex remains at 1 point.")

        break

    else:

        print("\nInvalid answer. Please enter Yes or No.")


# -----------------------------------------------------
# 5. INITIAL HEALTH AND INVENTORY
# -----------------------------------------------------

print("\n" + "=" * 55)
print("            INITIAL GAME SETTINGS")
print("=" * 55)

# Every character starts with 20 Health points.

health = 20

# Every character starts with one Healing Potion.

inventory = ["Wiggenweld Potion"]

print("\nStarting Health:", health)
print("Starting Inventory:", inventory)


# -----------------------------------------------------
# 6. HEALING POTION FUNCTION
# -----------------------------------------------------

# A Healing Potion restores 5 Health points.
# Maximum Health is 20.
# The potion is removed after it is used.

def use_healing_potion(character):

    if "Wiggenweld Potion" in character["Inventory"]:

        if character["Health"] < 20:

            character["Health"] += 5

            if character["Health"] > 20:
                character["Health"] = 20

            character["Inventory"].remove("Wiggenweld Potion")

            print("\nHealing Potion used successfully!")
            print("Current Health:", character["Health"])

        else:

            print("\nYour Health is already full!")

    else:

        print("\nYou do not have a Healing Potion!")


# -----------------------------------------------------
# 7. CHARACTER DICTIONARY
# -----------------------------------------------------

# Store all character information in one dictionary.

character = {
    "Name": name,
    "House": house,
    "Stats": stats,
    "Health": health,
    "Inventory": inventory,
    "Quidditch": quidditch
}


# -----------------------------------------------------
# 8. FINAL CHARACTER PROFILE
# -----------------------------------------------------

print("\n" + "=" * 55)
print("                CHARACTER PROFILE")
print("=" * 55)

print("\nCharacter Name:", character["Name"])
print("Hogwarts House:", character["House"])
print("Health:", character["Health"], "/ 20")

if character["Quidditch"]:
    print("Quidditch Team: Yes")
else:
    print("Quidditch Team: No")


# Display all character attributes.

print("\n------------- CHARACTER STATS -------------")

for attribute, points in character["Stats"].items():
    print(attribute, ":", points)


# Display inventory items.

print("\n---------------- INVENTORY ----------------")

for item in character["Inventory"]:
    print("-", item)


# -----------------------------------------------------
# 9. CHARACTER CREATION COMPLETED
# -----------------------------------------------------

print("\n" + "=" * 55)
print("         CHARACTER CREATION COMPLETED")
print("=" * 55)

print("\nYour Hogwarts adventure is ready to begin!")
print("Good luck,", character["Name"] + "!")

print("=" * 55)

