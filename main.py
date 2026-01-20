# Build a text-based version of the Tic Tac Toe game.
# © 2026 Ashley Hewerdine, HewerDesign.
import random

winning_lines = [
    (1, 2, 3), (4, 5, 6), (7, 8, 9),
    (1, 4, 7), (2, 5, 8), (3, 6, 9),
    (1, 5, 9), (3, 5, 7)
]

grid_ref = """
1  2  3
4  5  6
7  8  9
"""

grid_list = ["⬜️", "⬜️", "⬜️", "⬜", "⬜️", "⬜️", "⬜️", "⬜️", "⬜️"]

grid = f"""
{grid_list[0]} {grid_list[1]} {grid_list[2]}
{grid_list[3]} {grid_list[4]} {grid_list[5]}
{grid_list[6]} {grid_list[7]} {grid_list[8]}
"""

player_token = "❎"
cpu_token = "🅾️"



# reset the game with an empty grid, prints it to console, and sets player_turn.
def new_game():
    global grid_list

    grid_list = ["⬜", "⬜", "⬜", "⬜", "⬜", "⬜", "⬜", "⬜", "⬜"]

    print(grid)
    print(grid_ref)

    player_turn()

# Asks for input 1-9. Checks the box isn't already taken, and either rejects the move or changes the relevant box to the player token. Moves onto CPU turn.
def player_turn():
    global grid_list, grid

    selection = int(input("Select 1-9 to play:  "))
    if selection == 1 or selection == 2 or selection == 3 or selection == 4 or selection == 5 or selection == 6 or selection == 7 or selection == 8 or selection == 9:
        index = selection - 1
        if grid_list[index] == "⬜":
            grid_list[index] = player_token
            print(f"""
            {grid_list[0]} {grid_list[1]} {grid_list[2]}
            {grid_list[3]} {grid_list[4]} {grid_list[5]}
            {grid_list[6]} {grid_list[7]} {grid_list[8]}
            """)
            check_win()
            cpu_turn()
        else:
            print("Invalid selection.")
            player_turn()
    else:
        print("Invalid selection.")
        player_turn()

def cpu_turn():
    cpu_choice = random.randint(0, 8)
    if cpu_choice == 1 or cpu_choice == 2 or cpu_choice == 3 or cpu_choice == 4 or cpu_choice == 5 or cpu_choice == 6 or cpu_choice == 7 or cpu_choice == 8 or cpu_choice == 0:
        if grid_list[cpu_choice] == "⬜":
            grid_list[cpu_choice] = cpu_token
            print(f"""\n
                CPU takes their turn:
                
                {grid_list[0]} {grid_list[1]} {grid_list[2]}
                {grid_list[3]} {grid_list[4]} {grid_list[5]}
                {grid_list[6]} {grid_list[7]} {grid_list[8]}
                """)
            check_win()
            player_turn()
        else:
            cpu_turn()
    else:
        cpu_turn()

def check_win():
    for i in winning_lines:
        if grid_list[i[0] - 1] == player_token and grid_list[i[1] - 1] == player_token and grid_list[i[2] - 1] == player_token:
            print("Player wins!")
            play_again()
        elif grid_list[i[0] - 1] == cpu_token and grid_list[i[1] - 1] == cpu_token and grid_list[i[2] - 1] == cpu_token:
            print("CPU wins!")
            play_again()
        else:
            pass

def play_again():
    yes_no = input("Type y to play again?: ").lower()
    if yes_no == "y":
        new_game()
    # elif yes_no == "n":
    #     print("Thank you for playing!")
    #     game_running = False
    else:
        print("Invalid input.")
        play_again()

new_game()
