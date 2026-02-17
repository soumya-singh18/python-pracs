word = input("Enter the charachter: ")
if word.isupper():
    print("The character is uppercase: ",word)
elif word.islower():
    print("The character is lowercase: ",word)
elif word.isdigit():
    print("The character is digit: ",word)
elif not(word.isupper() or word.islower() or word.isdigit()):
    print("The character is special symbol: ",word)
else:
    print("pls enter valid char: ",word)
