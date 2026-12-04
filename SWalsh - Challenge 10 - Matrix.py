#Sonja Walsh
#W0157126
#Challenge 10 - Random Matrix

import random

def main():

    matrix = []

    for row in range(5):
        random_row = []
        for column in range(5):
            random_row.append(random.randint(1, 100))

        matrix.append(random_row)

    for column in matrix:
        for row in column:
            print(row, end=" ")
        print()
        print()

main()