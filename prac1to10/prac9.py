digit = int(input("Enter the number: "))
if digit <= 9 and digit <= -9 :
    print("Single digit ",digit)
elif digit <= 99 and digit <= -99:
    print("Double digit ",digit)    
elif digit <= 999 and digit <= -999:
    print("Three digit ",digit)
else:
    print("Pls enter integer ")        