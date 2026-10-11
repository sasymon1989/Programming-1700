print ("Here is your sub total of your bill: 85")

Sub_total = 85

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