word = eval(input("Enter word"))
if type(word) == str:
    print("It is a  string")
    if len(word) % 5== 0:
        print("The len is multiple of 5")
    else:
        print("The len is not multiple of 5")
else:
    print("Not a string")
