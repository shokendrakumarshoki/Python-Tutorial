#this is a sample code for error capture in python
a =10
b = int(input("enter a number: "))

try: # this block of code will be executed if there is no error
    c = a/b
    print(c)
except: # this block of code will be executed if there is an error
    print("something went wrong.")