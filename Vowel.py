# Get a character from the user
char = input("Enter a single character: ")

# Check if the character is a vowel (both uppercase and lowercase)
if char == 'A' or char == 'a' or \
   char == 'E' or char == 'e' or \
   char == 'I' or char == 'i' or \
   char == 'O' or char == 'o' or \
   char == 'U' or char == 'u':
    print(f"'{char}' is a vowel.")
else:
    print(f"'{char}' is not a vowel.")
