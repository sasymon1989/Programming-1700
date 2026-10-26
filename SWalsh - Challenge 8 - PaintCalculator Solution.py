#Sonja Walsh
#W0157126

#Paint Shop Calculator
import math

def print_intro():
    print("Welcome to the Paint Shop!")
    print("This program will help you calculate how many cans of paint you need to buy, based on the dimensions of your room.")

def main():
    print_intro()

    length = float(input("\nEnter the length of the room, in feet: "))
    width = float(input("Enter the width of the room, in feet: "))
    height = float(input("Enter the height of the room, in feet: "))

    totalArea = calculate_total_area(length, width, height)
    gallons_of_paint = get_gallons_needed(totalArea)
    print_output(totalArea, gallons_of_paint)

def calculate_total_area(length, width, height):
    totalArea = (length * height * 2) + (width * height * 2)
    return totalArea

def get_gallons_needed(totalArea):
    square_feet_per_gallon = 150.0
    gallons_of_paint = math.ceil(totalArea / square_feet_per_gallon)
    return gallons_of_paint

def print_output(totalArea, gallons_of_paint):
    print("\nThe total wall area of your room is {0} square feet.".format(totalArea))
    print("You will need {0} gallon(s) of paint. \n\nHappy Painting!".format(gallons_of_paint))


main()