# wap given char is alphabet or not
#  if is alpha when check it vowels or not 
word = input("Enter word: ")

if word.isalpha():
    print("Alphabet",word)
    if word in 'AEIOUaeiou' :
        print("not present vowels",word)
    else:
        print("present vowels",word)
else:
    print("Not Alphabet",word)
       

