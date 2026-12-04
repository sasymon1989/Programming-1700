#Sonja Walsh
#W0157126
#Problem Set 3 - Loops and Lists
#Program 2 - Message Redaction

def main():

    phrase = ""
    
    #enter a phrase
    #put in an endless loop so it loops back so user can enter again until they input 'quit'
    while phrase != "quit":
        phrase = input("Type a phrase (or quit to exit program): ").lower()
        if phrase == "quit":
            break
        
        letters = input("Type a comma-separated list of letters to redact: ").lower().strip()

        #turn input into a list
        letters_to_redact = [letter.strip() for letter in letters.split(",")]

        redacted_phrase = ""
        number_redacted = 0

        #create blank where letters used to be
        for letters_char in phrase:
            if letters_char in letters_to_redact:
                 redacted_phrase += "_"
                 number_redacted += 1
            else:
                 redacted_phrase += letters_char

        print(f"Number of letters redacted: {number_redacted}")

        print(f"Redacted phrase: {redacted_phrase}")

    print(f"The program has ended")

main()