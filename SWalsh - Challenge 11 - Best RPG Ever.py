#Sonja Walsh
#W0157126
#Challenge 11 - Best RPG Ever

import os
import sys
import readchar

def main():
    clear_screen()
    turn_off_cursor()

    # . means grass, ⛰ means mountain, ≈ means water
    game_map = [
        [".", ".", ".", ".","⛰","⛰","⛰","⛰",".", ".", ".", ".","⛰","⛰","⛰","⛰"],
        ["≈", "≈", ".",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰","⛰"],
        ["≈", "≈", "≈","≈",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰"],
        [".", ".", ".", ".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰","⛰","⛰","⛰"],
        ["≈", "≈", "≈",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰","⛰"],
        ["≈", "≈", "≈","≈",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰"],
        [".", ".", ".", ".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰","⛰","⛰","⛰"],
        ["≈", "≈", "≈",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰","⛰"],
        ["≈", "≈", "≈","≈",".",".",".",".", ".", ".", ".","⛰","⛰","⛰","⛰","⛰"]
        ] 
        
    player_row = 0
    player_column = 0
    map_in_game = True

    while map_in_game:
        clear_screen()

        for row in range(len(game_map)):
            for column in range(len(game_map[row])):
                if row == player_row and column == player_column:
                    print("☻", end = "")
                else:
                    print(game_map[row][column], end = "")
            print()
        

        user_input = readchar.readkey().upper().strip()

        if user_input == "Q":
            map_in_game = False

        if user_input == "W" and player_row > 0:
            if game_map[player_row -1][player_column] == ".": 
                player_row -= 1
        elif user_input == "S" and player_row < len(game_map) -1 :
            if game_map[player_row + 1][player_column] == ".": 
                player_row += 1
        elif user_input == "A" and player_column > 0:
            if game_map[player_row][player_column - 1] == ".": 
                player_column -= 1
        elif user_input == "D" and player_column < len(game_map[0]) -1 :
            if game_map[player_row][player_column + 1] == ".": 
                player_column += 1    

    print("Thanks for playing")

# clear the screen between moves, so the next time we print the map it will appear in the same place.
def clear_screen(): 
    os.system("cls")

#turns off the blinking cursor to make your game map look cleaner
def turn_off_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

#if you ever want to turn it back on...
def turn_on_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()

main()



