#Program 2 - Weekly Loan Calculator
#Sonja Walsh
#W0157126 October.2/2026

print("Weekly Loan Calculator")

#make inputs for user to enter their student debt, interest rate and loan term
loan = input("Enter the amount of loan: ")
interest = input("Enter the interest rate (%): ")
years = input("Enter the number of years: ")

#number of weeks in a year value to use in formula
weeks = 5200

#set variables for answers inputed by user
totalloan = float(loan)
interestanswer = float(interest)
yearsentered = float(years)

#calculate interest
percent = interestanswer/weeks

#calculate weekly payment using percent calulation and inputed answers
weekly_payment = (percent / (1 - (1 + percent) ** (-52 * yearsentered))) * totalloan

#display weekly payments
print("Your weekly payment will be: " + "{:.2f}". format(weekly_payment))
