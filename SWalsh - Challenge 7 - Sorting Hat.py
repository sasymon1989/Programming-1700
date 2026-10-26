#Sonja Walsh
#W0157126
#October 9/2026

#Create a program that simulates the Harry Potter sorting hat experience
#greet user with sorting hat chair
#user to input which house they desire
#if user doesn't write valid house program will state not a valid house and end
#if valid house inputed generate random number
#house will be choosen at random between 1 and 4
#once house is determined print decision
#if the user input matches print "You were put into your desired house. Why don't you indulge in a Chocolate Frog?"

import random

print("Welcome to the Hogwarts Sorting Hat!")

Housechoice = input("Which house do you hope to be in?: ").lower()

if Housechoice == "gryffindor" or Housechoice == "hufflepuff" or Housechoice == "ravenclaw" or Housechoice == "slitherin" :
    print("The Sorting Hat has made a decision...")
    ShuffleHouses = random.randint(1, 4)
    selected_house = ""
    isCorrectChoice = False
    if ShuffleHouses == 1 :
        
        selected_house = "gryffindor"

    elif ShuffleHouses == 2 :
        selected_house = "hufflepuff"        

    elif ShuffleHouses == 3 :
        selected_house = "ravenclaw"

    elif ShuffleHouses == 4 :
        selected_house = "slitherin"

    print("Your house is " + selected_house)
    if Housechoice == selected_house:
        print("You were put into your desired house. Why don't you indulge in a Chocolate Frog?")
        
else:
    print("That is not a valid Hogwarts House!")
