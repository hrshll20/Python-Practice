# Get character input
char = input("Enter a single character: ")

# Use match-case to check for vowels
match char:
    case 'a' | 'A' | 'e' | 'E' | 'i' | 'I' | 'o' | 'O' | 'u' | 'U':
        print(f"'{char}' is a vowel.")
    case _:
        print(f"'{char}' is not a vowel.")
