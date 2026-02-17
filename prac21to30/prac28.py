# wap to take output
names = ("apple" , "google" , "microsoft", "zoho")
i=0
while i<=len(names):
    j=0
    while j<=len(names[i]):
        if names[i][j] in 'AEIOUaeiou':
            print(names[i][j])
        j+=1
    i+=1   