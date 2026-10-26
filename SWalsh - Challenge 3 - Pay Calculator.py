#Write a program that takes two pieces of input data
#a pay rate per hour and the number of hours worked
#and output the total pay. Any hours over 40 are paid at time and a half.


Rate_Hours = input("What is your hourly pay rate: ")
Week_Hours = input("How many hours did you work this week: ")

Total_Rate = float(Rate_Hours)
Total_Hours = float(Week_Hours)

if Total_Hours > 40:
    Rate_OT = ((Total_Hours-40)*Total_Rate*1.5)+Total_Rate*40
    print("you made " + str(Rate_OT) + " this week, including overtime pay.")

if Total_Hours <= 40:
    Total_pay = Total_Rate * Total_Hours
    print("you made " + str(Total_pay) + " this week.")