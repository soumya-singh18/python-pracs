a = 1
b = True 
print(a>b)
# false

# c = 3+4j
# d = True
# print(c>d)
# true

e = 4.4
f = 5.5
print(e>f)
# false

g = [10,20,30,40]
h = [30,20,40,10]
print(g>h)
# false

i = [10,20,30,40]
j = [30,20,40,10]
print(i>j)
# false


k = (10,20, "harsh", 3.3, True)
l = (12,3,True, "somu", 4.4)
print(k>l)
# false

m = [[2,3],[4,5]]
n = ([2,3],[4,5])
print(m>n)
# false

# o = {1,2,"harsh",4.4}
# p = {1,2,3,40,"somu" , True}
o = {1,2,3,4}
p = {1,2,3,4,5}
print(o>p)
# false

q = {'a' : 30, 'b' : 40,'c':50}
r = {'a' : 30, 'b' : 40 , 'c' : 50}
print(q>r)
# false