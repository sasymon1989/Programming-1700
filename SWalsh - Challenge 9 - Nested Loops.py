#Sonja Walsh
#W0157126
#Challenge 9 - Nested Loops

def main():

    should_run_again = True
    print("Welcome to the word processor!")
    
    while should_run_again:

        number_of_words = []
        words = input("Enter some words separated by spaces: ")

        word_list = words.split(" ")
        
        print("Here are the words you wrote: ")
        for word in word_list:
            print(word)
        
        number_of_words = len(word_list)
        print(f"There are {number_of_words} words!")        
        
        shortest_word = get_shortest_word(word_list)
        shortest_word_length = len(shortest_word)
        print(f"The shortest word is: {shortest_word} which has {shortest_word_length} chars")

        longest_word = get_longest_word(word_list)
        longest_word_length = len(longest_word)
        print(f"The longest word is: {longest_word} which has {longest_word_length} chars")

        average_word_length = get_average_word_length(word_list)
        print(f"The average word length is: {average_word_length}")

        while True:
            user_input = input("Would you like to run again (Y/N)").upper().strip()
            if user_input in ["Y", "N"]:
                if user_input == "N":
                    should_run_again = False
                    break
                else:
                    break
            else:
                print("Please enter valid input (Y/N)!")

def get_shortest_word(word_list):
    shortest_word = word_list[0]

    for word in word_list:
        if len(word) < len(shortest_word):
            shortest_word = word

    return shortest_word

def get_longest_word(word_list):
    longest_word = word_list[0]

    for word in word_list: 
        if len(word) > len(longest_word):
            longest_word = word

    return longest_word

def get_average_word_length(word_list):
    total_word_length = 0
    for word in word_list:
        total_word_length += len(word)

    return total_word_length/len(word_list)



main()
