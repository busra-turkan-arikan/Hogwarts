
from player import create_character
from rooms import rooms, explore_rooms
from combat import final_battle


# CREATE CHARACTER
hero = create_character()


# EXPLORE THE THREE ROOMS
result = explore_rooms(hero, rooms)


# START FINAL BATTLE
if result == "finished" and hero["health"] > 0:

    print("\nYou have reached the final room!")
    print("Voldemort is waiting for you...")

    final_battle(hero)

elif result == "quit":

    print("\nYou left Hogwarts.")

elif hero["health"] <= 0:

    print("\nGame Over!")
    print("You lost all your health.")
