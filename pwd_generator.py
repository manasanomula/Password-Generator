import random
import string

def password_generate (min_length, numbers = True, special_char = True):
    letters = string.ascii_letters
    digits = string.digits
    special = string.punctuation
    
    characters = letters 
    if numbers:
        characters += digits
    if special_char:
        characters += special
    
    password = ""
    meets_criteria = False
    has_specials = False
    has_numbers = False
    
    while not meets_criteria or len(password) < min_length:
        new_char = random.choice(characters)
        password += new_char
        
        if new_char in digits :
            has_numbers = True
        elif new_char in special:
            has_specials = True
        
        meets_criteria = True
        if numbers:
            meets_criteria = has_numbers
        if special_char:
            meets_criteria = meets_criteria and has_specials
            
    return password

min_length = int(input("Enter the minimum length:"))
has_numbers = input("do you want to have any numbers (yes/no):").lower() == "yes"
has_specials = input("do you want to have any characters (yes/no):").lower() == "yes"
password = password_generate(min_length , has_numbers , has_specials)
print("The generated password is:", password)