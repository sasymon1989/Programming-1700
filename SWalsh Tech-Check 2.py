#Sonja Walsh
#W0157126
#Tech-Check 2 - October 13/2026

provincialTR = 0.06
federalTR = 0.25
dependentsTR = 0.02

print("Tax Withholding Calculator")

salary = input("Please enter the full amount of your weekly salary: ")
dependents = input("How many dependents do you have? ")

salarynum = float(salary)
dependentsnum = int(dependents)

provincialWH = provincialTR * salarynum
federalWH = federalTR * salarynum
dependentsD = (salarynum * dependentsTR) * dependentsnum

totaltaxWH = provincialWH + federalWH - dependentsD

takehome = salarynum - totaltaxWH

print("Provincial Tax Withheld: $" + "{:.2f}". format(provincialWH))
print("Federal Tax Withheld: $" + "{:.2f}". format(federalWH))
print("Dependent Deduction for " + (dependents) + " dependents: $" + "{:.2f}". format(dependentsD))
print("Total Withheld: $" + "{:.2f}". format(totaltaxWH))
print("Total Take-Home Pay: $" + "{:.2f}". format(takehome))