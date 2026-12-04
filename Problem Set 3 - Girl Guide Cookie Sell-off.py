#Sonja Walsh
#W0157126
#Problem Set 3 - Loops and Lists
#Program 3 - Girl Guide Cookie Sell-off

def main():

    #how many girl guides
    num_guides = int(input("Enter the number of guides selling cookies: "))
    
    guide_names = []
    sold_boxes = []

    #input name and boxes sold
    for guides in range(1, num_guides +1):
        guide_name = input(f"\nEnter the name of guide #{guides}: ")
        guide_sold = int(input(f"Enter the number of boxes sold by {guide_name}: "))

        #save lists
        guide_names.append(guide_name)
        sold_boxes.append(guide_sold)

    total_boxes_sold = sum(sold_boxes)
    average_sold_boxes = total_boxes_sold/ len(sold_boxes)
    print(f"\n\nThe average number of boxes sold by each guide was {average_sold_boxes:.1f}\n")

    print("Guide            Prizes Won:")
    print("------------------------------------------------------------------------------")

    #above average get 'Super Seller Badge'
    #atleast one box sale gets 'Left over cookies'
    #no sales gets blank response
    #highest sales gets trip to aruba

    highest_box_count = max(sold_boxes)

    for guide in range(len(sold_boxes)):
        if sold_boxes[guide] == highest_box_count:
            print(f"{guide_names[guide]}            - Trip to Girl Guide Jamboree in Aruba!")

        elif sold_boxes[guide] > average_sold_boxes:
            print(f"{guide_names[guide]}            - Super Seller Badge")

        elif sold_boxes[guide] > 0:
            print(f"{guide_names[guide]}            - Left over cookies")

        else:
            print(f"{guide_names[guide]} -              ")

main()