#Program 3 - Imperial to Metric Conversion
#Sonja Walsh
#W0157126

print ("Imperial To Metric Conversion")

#get the user to enter the weight values into the program
tons =      float(input("Enter the number of tons: "))
stone =     float(input("Enter the number of stone: "))
pounds =    float(input("Enter the number of pounds: "))
ounces =    float(input("Enter the number of ounces: "))

#formula to get value final value 'kilos'
total_ounces =  (35840 * tons) + (224 * stone) + (16 * pounds) + ounces
total_kilos =   total_ounces / 35.274
extra_kilos =   total_kilos % 1000
kilos =         int(extra_kilos)


#formula using the answer from kilo to convert to grams
#switch to float so decimals will show with final answer
grams = float((extra_kilos - kilos)* 1000)


#formula to convert total kilos to tons
metric_tons = int(total_kilos / 1000)


#print the outcome of the users inputs in the proper conversions
#format grams to show only one decimal place
print ("The metric weight is " + str(metric_tons) + " metric tons, " + str(kilos) + " kilos, and " + "{:.1f}". format(grams) + " grams.")
