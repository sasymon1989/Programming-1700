#Class Sept22/2026 Follow along

#Note: Print string#
#my_string1 = "Hello"
#my_string2 = 'Hello'
#print(my_string1)
#print(my_string2)


#print("It's friday")
#print("I said \"it is my birthday!\"")

#Note: how to do a new line for each word#
#print("line\none\nLine\ntwo")
#my_string_with_newlines = "line\none\nLine\n\n\n\ntwo"
#print(my_string_with_newlines)

#Note: How to do multiple lines another way#
#my_multiline_string = """This is my string.
#This is another line.
#This is yet another line."""
#print(my_multiline_string)

#Note: even just print will print this#
#print("""This is my string.
#This is another line.
#This is yet another line.""")

#Note: New line to fill out an input#
#answer = input("Give me some input:\n")

#Note: If you want to tab the text#
#my_string1 = "Name:\tSonja"
#my_string2 = "Pet:\tCat"
#My_string3 = "Car:\tToyota"
#print(my_string1)
#print(my_string2)
#print(My_string3)

#Note: If you want to print a backslash#
#my_string1 = "Name:\\Sonja"
#print(my_string1)

#Note: Adding a file#
#my_path = "c:\\windows\folder\file.jpg"
#print(my_path)

#class activity#
#name = input("What is your name: ")
#phrase = input("Share a short phrase: ")
#print("Never gonna give you up")
#print(f"Never gonna let you down, {name}")
#print(f"Never gonna run around and desert you\nNever gonna make Simon cry {name}")"
#print(f"""Never gonna say {phrase}
#Never gonna tell a lie and hurt you""")


#Note: turn text to upper or lower case#
#my_string = "HelloS".lower()
#my_string = "hello".upper()
#print(my_string)

#answer = input("would you like to skip school to play GTA6? Yes/No: ").lower()
# check if the answer was 'yes'

#answer = input("would you like to skip school to play GTA6? Yes/No: ")
#answer.lower()
# Strings are immutable = you can't modify them
# Still comes as caps if you input caps
# Change it to answer = answer.lower
#answer = answer.lower()
#print(answer)

#answer = input("Give me a string: ")
#answer = answer.title()
#print(answer)

#answer = input("Give me a string: ")
#answer = answer.capitalize()
#print(answer)

#answer = input("Give me a string: ")
#amount_of_o = answer.count("o")
#Note: This will count the number of the letter o appears in the answer submitted#
#print(amount_of_o)

#answer = input("Give me a string: ")
#replaced_string = answer.replace(" ", "-")
#Note: replace one character with another one#
#print(replaced_string)

#print("Sonja1".isalpha()) #False because of the number#
#print("SONJA WALSH".isalpha()) #False because space#
#print("Sonja".isnumeric()) #False because only letters#
#print("157126".isnumeric()) #True because numbers#
#print("w0157126".isalnum()) #Both numbers and letters appear true#

#In Class Activity 2#
answer = input("Give me a short phase: ")
amount_of_o = answer.count("o")
print(amount_of_o)
replace_answer = answer.replace("s", "z")
print(replace_answer)
print(answer())
print(answer.isalnum())


#Notes: plan out our code#
# get number of cups of coffee from the user
number_of_cups = ""

# create a number_of_cups variable

# create a tax variable
tax_rate = 1.15

# create a total_cost variable
# creat a variable called cup_price to store the cost of a cup of coffee (set it to 1.25 for now)


# ask the user how many cups of coffee they want

# store the users answer in number_of_cups

# convert the nunber_of_cups to an integer (it is currently a string)


# set total_cost = number_of_cups * cup_price

# apply tax to total cost

# output the total cost