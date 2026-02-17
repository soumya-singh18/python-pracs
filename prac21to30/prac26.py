##write a program to access the values from given string name=yallesh
##write a program to extract upper case lower case digits special characters separately from the given string

# wap to print product of n natural number
# n = int(input('Enter the number: '))
# i = 1
# product=1
# while i<=n:
#     product = product*i
#     i+=1
# print(product)

# wap to print factorial
# n = int(input('Enter the number: '))
# i = 1
# product=1
# while i<=n:
#     product = product*i
#     i+=1
# print(product)

# wap to acces given value from given string
# name = "soumya"
# i=0
# while i<=len(name)-1:
#         print(name[i],end=" ")
#         i+=1  


# wap to extract from given list 

# lst=[1,"somu", "harsh", True]
# i= 0
# while i<=len(lst)-1:
#     print(lst[i],end=" ")
#     i = i+1



# wap to extract uppercase , lowercase , digits, specail char from the given string email="somu@gmail.com"

email = "Somu@Gmail.com"
i = 0
while i<=len(email)-1:
    if email[i].isupper():
        print("up",email[i],end=" ")
    elif email[i].islower():
        print("low",email[i],end=" ")
    elif email[i].isalnum():
        print("dig",email[i],end=" ")
    else: 
        print("specail",email[i],end=" ")
    i+=1        





#\

