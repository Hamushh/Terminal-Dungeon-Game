import os
import msvcrt
import random

WIDTH = 60
HEIGHT = 20

MAP = (
    ["#" * WIDTH]
    + ["#" + "." * (WIDTH - 2) + "#" for _ in range(HEIGHT - 2)]
    + ["#" * WIDTH]
)
# Turn each row (a string) into a list of characters so we can edit tiles.
grid = [list(row) for row in MAP]

# Coin positions as (x, y). Add or change these however you like.
COIN_SPOTS = [(6, 2), (20, 4), (33, 3), (10, 9), (28, 12), (5, 15), (36, 15)]
for cx, cy in COIN_SPOTS:
    grid[cy][cx] = "$"

player_x = 8
player_y = 7
monster_x = 2
monster_y = 1
score = 0
turn = 0
total_coins = len(COIN_SPOTS)


def clear_screen():
    os.system("cls")


def draw():
    clear_screen()
    for y, row in enumerate(grid):
        line = ""
        for x, tile in enumerate(row):
            if x == player_x and y == player_y:
                line += "@"
            elif x == monster_x and y == monster_y:
                line += "M"
            else:
                line += tile
        print(line)
    print()
    print(f"Score: {score}")
    print("Move: WASD    Quit: Q")


def is_walkable(x, y):
    if y < 0 or y >= len(grid):
        return False
    if x < 0 or x >= len(grid[y]):
        return False
    return grid[y][x] != "#"

def move_monster():
    global monster_x, monster_y
    if player_x > monster_x:
        monster_x += 1
    elif player_x < monster_x:
        monster_x -= 1
    if player_y > monster_y:
        monster_y += 1
    elif player_y < monster_y:
        monster_y -= 1


def main():
    global player_x, player_y, score, turn
    while True:
        draw()
        key = msvcrt.getwch().lower()

        if key == "q":
            break

        new_x, new_y = player_x, player_y
        if key == "w":
            new_y -= 1
        elif key == "s":
            new_y += 1
        elif key == "a":
            new_x -= 1
        elif key == "d":
            new_x += 1

        if is_walkable(new_x, new_y):
            player_x, player_y = new_x, new_y
            turn += 1

            if grid[player_y][player_x] == "$":
                score += 1
                grid[player_y][player_x] = "."

                if score == total_coins:
                    draw()
                    print("""
  ==============================
  =                            =
  =        YOU WON!            =
  =   All coins collected!     =
  =                            =
  ==============================
""")
                    break

            if turn % 2 == 0:
                move_monster()

            if (monster_x == player_x) and (monster_y == player_y):
                draw()
                print("The Monster Got You!!")
                break


main()