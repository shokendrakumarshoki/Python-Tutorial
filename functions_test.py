#Defining and Calling a Function
def hello_world():
    return "Hey bro, welcome to the world of python programming!"

a = hello_world()
print(a)

#Parameters and Return Values
def add_numbers(c, d):
    result = c + d
    return result

total = add_numbers(5, 3)
print(total)

#Flexible Ways to Pass Arguments
def greet_user(name="Guest"):
    print(f"Hello, {name}!")

greet_user()        
greet_user("Rohan")