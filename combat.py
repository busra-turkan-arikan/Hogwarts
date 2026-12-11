
import random
from rooms import lose_health


def final_battle(hero):

    voldemort_health = 10

    print("\n==============================")
    print("       FINAL BATTLE")
    print("==============================")

    print("\nYou enter a dark and silent room...")
    print("Suddenly, a familiar dark figure appears.")
    print("\nVoldemort: So... you finally came.")
    print("Voldemort: Do you really think you can defeat me?")
    print("\nThis will be your hardest battle.")
    print("Prepare yourself, young wizard!")
    print("\nThe final battle begins!")
    print("Player:", hero["name"])
    print("House:", hero["house"])
    print("Your Health:", hero["health"])
    print("Voldemort's Health:", voldemort_health)

    while hero["health"] > 0 and voldemort_health > 0:

        print("\nWhat do you want to do?")
        print("1. Attack")
        print("2. Use Potion")
        print("3. Quit")

        choice = input("Your choice: ").strip()

        # PLAYER ATTACK
        if choice == "1":

            roll = random.randint(1, 6)
            damage = roll + hero["Reflex"]

            voldemort_health = voldemort_health - damage

            if voldemort_health < 0:
                voldemort_health = 0

            print("\nYou attacked Voldemort!")
            print("Dice:", roll)
            print("Reflex:", hero["Reflex"])
            print("Total damage:", damage)
            print("Voldemort's Health:", voldemort_health)
            if damage >= 8:
                print("What a powerful attack! Voldemort struggles to stand!")
            elif damage >= 5:
                print("A strong hit! Voldemort steps backwards!")
            else:
                print("Your attack hits Voldemort, but he is still standing!")

        # USE POTION
        elif choice == "2":

            if "Potion" not in hero["inventory"]:
                print("\nYou don't have a Potion!")
                continue

            if hero["health"] >= 20:
                print("\nYour health is already full!")
                continue

            hero["health"] = hero["health"] + 5

            if hero["health"] > 20:
                hero["health"] = 20

            hero["inventory"].remove("Potion")

            print("\nYou used a Healing Potion!")
            print("Your Health:", hero["health"])
            print("You feel stronger again. You are ready to continue the fight!")

        # QUIT
        elif choice == "3":

            print("\nYou left the battle.")
            return "quit"

        else:

            print("\nInvalid choice!")
            continue

        # CHECK VOLDEMORT'S HEALTH
        if voldemort_health <= 0:
            print("\nVoldemort falls to the ground...")
            print("The dark magic disappears.")
            print("You have defeated the Dark Lord!")
            print("Hogwarts is safe again.")
            break

        # VOLDEMORT ATTACK
        voldemort_damage = random.randint(1, 4)

        print("\nVoldemort raises his wand!")
        print("A dark spell flies towards you!")

        lose_health(hero, voldemort_damage)

        if voldemort_damage >= 3:
            print("A powerful dark spell! You struggle to recover!")
        else:
            print("You manage to resist most of the attack!")

    # GAME RESULT
    if hero["health"] <= 0:

        print("\nYou have been defeated!")
        print("Your strength is fading...")
        print("Voldemort has won this battle.")
        print("The fate of Hogwarts remains in darkness...")

        return "lost"

    else:

        print("\nCongratulations!")
        print("You defeated Voldemort!")
        print("You saved Hogwarts!")

        return "won"
