#Sonja Walsh
#w0157126

print("Canadian Online Store")
country = input("What is your destination country: ").lower()
purchase = float(input("What is your total Purchase price: "))


if country == "canada":
    province = input("Which province are you shipping to:").lower()


    if province == "new brunswick" or province == "ontario" or province == "nova scotia":

        tax = 1.15
        Totalpurchase = purchase * tax

        print("Your new total, including HST is $" + "{:.2f}". format(Totalpurchase))

    elif province == "manitoba" or province == "saskatchawan" or province == "british columbia" or \
        province == "quebec" or province == "pei" or province == "prince edward island" or \
        province == "yukon" or province == "northwest territories" or province == "nunavut":

        tax = 1.10
        Totalpurchase = purchase * tax

        print("Your new total, including HST is $" + "{:.2f}". format(Totalpurchase))

    elif province == "alberta":

        tax = 1.05
        Totalpurchase = purchase * tax
        
        print("Your new total, including GST is $" + "{:.2f}". format(Totalpurchase))

else:
    print("Your total purchase is $" + str(purchase))

print("Thank you for your business.")
