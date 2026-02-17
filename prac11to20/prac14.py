data = eval(input("Enter the data type: "))
if type(data) in (str, tuple, set, dict,list):
    print("Multi-value datatype ")
    if type(data) in (tuple,str):
        print("immutable")
    else:
        print("mutable")
else:
    print("enter valid datatype")