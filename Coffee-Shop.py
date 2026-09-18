print("Welcome to the coffee shop!")
print("This program will display the total price based on how many coffees you order!")

answer = input("How many cups do you want?: ")

coffee_price = 1.25
answer_as_int = int(answer)

final_price = coffee_price * answer_as_int

print("you ordered " + answer + "coffees. final price: " + str(final_price))
print(final_price)
