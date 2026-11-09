def main():

    name = ""
    while name != "done":
        name = input("Enter as many names as you'd like. Type done when all names are entered: ").lower()
        if name != "done":
            print(f"Hello {name}")
    
    print("Program has ended")

main()