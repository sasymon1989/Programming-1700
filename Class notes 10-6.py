
#program example 1
won_lottery = True
prize_amount = 1_000_000 # underscore has no effect, just allows us to read easier! 

# this is called a 'nested if statement'. It is an if statement within an if statement
if won_lottery and prize_amount >= 1_000_000:
     print("You can retire")
else:
    print("You can't retire")

#program example 2
username = input("Enter your username: ")
password = input("Enter your password: ")

if username == "ADMIN" and password == "LET_ME_IN":
    print("You are signed in as the admin.")
elif username == "STUDENT" and password == "homeworkEnjoyer123":
    print("You are signed in as a student")

print("thanks for using our system.")

#program example 3
print("Welcome to the theater")
age = int(input("What is your age: "))

ticket_price = 20

if age < 13 or age >= 65:
    print("You get a discount.")
    ticket_price = 15

print("Your ticket will be:", ticket_price)

#program example 4
print("Welcome to the 'Is it the weekend?' checker.")

day = input("What day is it?: ").upper()

if day == "SATURDAY" or day == "SUNDAY":
    print("It's the weekend. Yay!")
else: 
    print("That's not a weekend day... boo!")

print("Thanks for using the app. Bye!")

#program example 5
month = "Sep"

if month == "Sep" or month == "Apr" \
    or month == "Jun" or month == "Nov":
    print("There are 30 days in this month")