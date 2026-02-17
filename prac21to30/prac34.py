lst=[12,'hai',89,6.7,'python']
out={}
for value in lst:
    if type(value)==str:
        count=0
        for ch in value:
            if ch in 'AEIOUaeiou':
                count+=1
        out[value]=count
print(out)