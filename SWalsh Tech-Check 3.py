#Sonja Walsh
#W0157126

#Tech Check 3

def print_intro():
    print("Grade Point Calculator")
    print("Valid letter grades that can be entered: A, B, C, D, F.")
    print("Valid grade modifiers are +, - or nothing.")
    print("All letter grades except F can include a + or - symbol.")
    print("Calculated grade point value cannot exceed 4.0.")

def main():
    print_intro()

    grade = input("Please enter a letter grade: ").upper()
    numeric_grade = calculate_grade_letter(grade)

    if numeric_grade is None:
        print("You entered an invalid letter grade.")
        print_output(0)
    else:

        grade_modifier = input("Please enter a modifier (+, - or nothing): ")

        total_grade = calculate_grade_modifier(numeric_grade, grade_modifier)
        
        print_output(total_grade)

def calculate_grade_letter (grade):
    if grade == "A":
        numeric_grade = 4
    elif grade == "B":
        numeric_grade = 3
    elif grade == "C":
        numeric_grade = 2
    elif grade == "D":
        numeric_grade = 1
    elif grade == "F":
        numeric_grade = 0
    else: 
        return None
    
    return numeric_grade

def calculate_grade_modifier(numeric_grade, grade_modifier):
    if numeric_grade == 0:
        return 0

    if grade_modifier == "+":
        total_grade = numeric_grade + 0.3
    elif grade_modifier == "-":
        total_grade = numeric_grade - 0.3
    elif grade_modifier == "":
        total_grade = numeric_grade
    return min(total_grade, 4.0)


def print_output(total_grade):
    print(f"The numeric value is: {total_grade:.1f}")




main()
