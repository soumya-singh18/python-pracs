data = eval(input("Enter the data type "))
if type(data) in (int, float, bool,complex):
    print("The data is single value data type ", data)
else:    
    print("The data is not single value data type ", data)