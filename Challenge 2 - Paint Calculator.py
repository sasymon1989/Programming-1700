print("Welcome to the home improvement store!")
print("This program will display the amount of paint you will need to cover the walls in your family room")

answer1 = input("How many walls do you need to paint?: ")
answer2 = input("What is the width of your wall?: ")
answer3 = input("What is the height of your wall?: ")


one_gallon_sqf = 150
number_of_walls = int(answer1)
width = int(answer2)
height = int(answer3)


total_area = number_of_walls * width * height
total_gallons = total_area / one_gallon_sqf

print("you will need " + str(total_gallons) + " gallons of paint to complete your project.")

print(total_gallons)