#Sonja Walsh
#W0157126
#Problem Set 3 - Loops and Lists
#Program 1 - Time Sheet

def main():

    hours_per_day = []

    for days in range(5):
        hours = float(input(f"Enter hours worked on Day # {days+1}: "))
        hours_per_day.append(hours)

    print("-----------------------------------------------------------")
    
    #list the highest hours
    highest_hours = max(hours_per_day)
    highest_days = []
    for day in range(len(hours_per_day)):
        if hours_per_day[day] == highest_hours:
            highest_days.append(day+1)
    print("The most hours worked was on: ")

    #link up the correct day with the highest day
    for day in highest_days:
        print(f"Day #{day} when you worked {highest_hours} hours.")

    print("-----------------------------------------------------------")


    weekly_hours = sum(hours_per_day)
    print(f"The total number of hours worked was: {weekly_hours}")

    average_hours = weekly_hours / len(hours_per_day)
    print(f"The average number of hours worked each day was: {average_hours}")

    print("-----------------------------------------------------------")

    print("Days you slacked off (i.e. worked less than 7 hours):")
    #start at day 1 and check the list for days slacked off
    for day, hours in enumerate(hours_per_day, start=1):
        if hours < 7:
            print(f"Day #{day}: {hours:.0f} hours")


main()