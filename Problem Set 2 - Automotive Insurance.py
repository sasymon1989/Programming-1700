#Sonja Walsh
#w0157126
#Program 3 - Auto Insurance

#enter gender type, other, male or female
#enter clients age
#enter the price of the vehicle you are insuring
gender = input("Are you 'Male' or 'Female' or 'Other': ").lower()
age = int(input("Enter your age: "))
vehicle_price = float(input("Enter the purchase price of the vehicle: "))

#decide price based on gender entered and age entered
#calculate inurance price on a monthly basis for the year
if gender in ("male", "other") and age <= 25:
    insurance_price = (vehicle_price * 0.25)/12
elif gender == "female" and age <= 25:
    insurance_price = (vehicle_price * 0.20)/12

elif gender in ("male", "other") and age <= 40:
    insurance_price = (vehicle_price * 0.17)/12
elif gender == "female" and age <= 40:
    insurance_price = (vehicle_price * 0.15)/12

elif gender in ("male", "other") and age <= 70:
    insurance_price = (vehicle_price * 0.10)/12
elif gender == "female" and age <= 70:
    insurance_price = (vehicle_price * 0.10)/12

#output the monthly cost to insure the vehicle
print(f"Your monthly insurance will be $ {insurance_price:.2f}")