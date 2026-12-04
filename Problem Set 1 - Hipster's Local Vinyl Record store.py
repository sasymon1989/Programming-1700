#Program 1 - Hipster's Local Vinyl Records
#Sonja Walsh
#W0157126 October 2/2026

#create sales program for record orders

#create input for user to enter customer name, travel and price of purchase
customer = input("Enter the customer's name: ")
kilometers = input("Enter the distance in kilometers for deliver: ")
purchase = input("Enter the cost of records purchased: ")

#create variables for answers inputed by user
subtotal = float(purchase)
kilometerstravelled = float(kilometers)

#values for tax and shipping fees
tax = 1.14
fee = 15

#formula to calculate tax and shipping fee
totalpurchase = subtotal * tax
delivery = kilometerstravelled * fee

#formula to calculate the total price including shipping and tax
finalbill = delivery + totalpurchase

#display customer order and summary of purchase
print("Purchase summary for " + str(customer))
print("Delivery Cost: $" + "{:.2f}". format(delivery))
print("Purchase Cost: $" + "{:.2f}". format(totalpurchase))
print("Total Cost   : $" + "{:.2f}". format(finalbill))
