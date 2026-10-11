#print ("Your original bill amount is: 85")

#Sub_total = 85

Sub_total_answer = input("Please enter your original bill amount:")
print("Your original bill amount is: ")
print (Sub_total_answer)

Sub_total = float(Sub_total_answer)
#must be float to use decimals in input

amount_tip = 0.20
tax_cal = 0.15

sub_tax = Sub_total * tax_cal

print ("Your tax is:")
print (sub_tax)

Sub_tip = Sub_total * amount_tip

print ("Your tip is:")
print (Sub_tip)


final_bill = Sub_tip + sub_tax + Sub_total
print ("Your total is:")
print (final_bill)