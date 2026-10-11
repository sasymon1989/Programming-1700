purchase = input("How much is the total purchase?")

subtotal = float(purchase)

shipping = 10


if subtotal >= 50:
    print("You qualified for free shipping")
else:
    total = subtotal + shipping
    print("You will be charged $10 for shipping")
    print(total)


print("Thank you for your business")