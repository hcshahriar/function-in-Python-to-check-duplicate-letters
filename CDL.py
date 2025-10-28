def check_duplicate_letters(input_string):
   
    input_string = input_string.lower()
    
   
    seen_letters = set()
    
   
    for char in input_string:
       
        if char.isalpha():
           
            if char in seen_letters:
                return True
            seen_letters.add(char)
    
   
    return False


input_string = "Hello"
if check_duplicate_letters(input_string):
    print("The string contains duplicate letters.")
else:
    print("The string does not contain duplicate letters.")
