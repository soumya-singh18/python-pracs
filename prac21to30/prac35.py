lst=[12,'hai',89,6.7,'python']
out=set()
for value in lst:
    if type(value)==str:
        rev='' 
        for ch in value:
            rev=ch+rev
            out.add(rev)
        else:
            out.add(value)
            print(out)


    