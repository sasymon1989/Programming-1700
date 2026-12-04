#Sonja Walsh
#W0157126
#Program 2 - Erewhon Mobile Data Plans

#enter mobile data used
data_usage = float(input("Enter data usage (Mb): "))

#calculate cost based on data usage
if data_usage <= 200:
    data_charge = 20
elif data_usage <= 500:
    data_charge = 0.105 * data_usage
elif data_usage <= 1000:
    data_charge = 0.110 * data_usage
    
#if over 1GB of data used charge flat rate
else:
    data_charge = 118

#output total bill
print(f"Total charge is ${data_charge:.2f}")