a = [1,2,3,4,5] #this is a list

a[3]=100 

b = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15] #this is a list

c = [1,2,3,4] #this is a list

d = (1,2,3,4,5) #this is a tuple

e = {1,2,3,4,5} #this is a set

f = {
    "one": 1,
    "two": 2,
    "three": 3
} #this is a dictionary

print(a) #this is an index

print(a[4]) #this is an index


result = b[3:10] #this is a slice
print(result) #this is a slice

c.append(5)
print(c) #this is an append

print(d[2])
print(e)  
print(f["one"])