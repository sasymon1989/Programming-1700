#Sonja Walsh
#W0157126
#Program 1 - Lanscape Calculator

#input the house number
#enter depth of property and width to find out total squarefootage
#pick out type of grass to be planted
#enter how many trees would be planted
house = input("Enter House Number: ")
depth = float(input("Enter property depth (feet): "))
width = float(input("Enter property width (feet): "))
grass_type = input("Enter type of grass (fescue, bentgrass, campus): ").lower()
number_of_trees = int(input("Enter the number of trees: "))

#calculate cost to purchase trees, if trees are requested
tree_fee = 100 * number_of_trees
base_labour_fee = 1000

total_property_size = depth * width

#calculate fee based on size of property and grass type
if grass_type == "fescue":
    grass_fee = 0.05 * total_property_size
elif grass_type == "bentgrass":
    grass_fee = 0.02 * total_property_size
elif grass_type == "campus":
    grass_fee = 0.01 * total_property_size

else:
    print("This was an invalid grass type.")
    exit()

Final_Cost = base_labour_fee + grass_fee + tree_fee

#add additional charge if property is over 5000 squarefeet
if total_property_size >= 5000:
    Final_Cost = Final_Cost + 500

#output final bill
print(f"Total cost for house {house} is: ${Final_Cost:.2f}")