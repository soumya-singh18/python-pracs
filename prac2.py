a = 1
b = True 
print(a==b)

c = 3+4j
d = True
print(c==d)

e = 4.4
f = 5.5
print(e==f)

g = [10,20,30,40]
h = [30,20,40,10]
print(g==h)

i = [10,20,30,40]
j = [30,20,40,10]
print(i==j)


k = (10,20, "harsh", 3.3, True)
l = (12,3,True, "somu", 4.4)
print(k==l)

m = [[2,3],[4,5]]
n = ([2,3],[4,5])
print(m==n)

# o = {1,2,"harsh",4.4}
# p = {1,2,3,40,"somu" , True}
o = {1,2,3,4}
p = {1,2,3,4,5}
print(o==p)

q = {'a' : 30, 'b' : 40,'c':50}
r = {'a' : 30, 'b' : 40 , 'c' : 50}
print(q==r)
