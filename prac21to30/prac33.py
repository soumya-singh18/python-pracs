lst = ['hai', 89, 6.7, 'python']

result = []

for i in lst:
    for j in lst:
      if lst == 'AEIOUaeiou'
      if type(i) == str:
        result.append(i)

print(result)



lst = [12, 'hai', 89, 'program', 6.7, 'python']

result = []

for i in lst:
    if type(i) == str:
        rev = ""
        for ch in i:
            rev = ch + rev
        result.append(rev)
    else:
        result.append(i)

print(result)



st = "python is very easy"

words = st.split()
result = {}

for word in words:
    count = 0
    for ch in word:
        count = count + 1
    result[word] = count

print(result)