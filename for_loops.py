#for loops in python
numbers = [1, 2, 3, 4, 5]

for i in numbers:

    if i == 1:
        print('One')

    elif i == 2:
        print('Two')
    elif i== 3:
        print('Three')
    else:
        print('Shokendra')

# work of range function in python
for i in range(10):

    if i == 1:
        print('One')

    elif i == 2:
        print('Two')
    elif i== 3:
        print('Three')
    else:
        print('Shokendra')

#prints all the items in the list
fruits = ["apple", "banana", "cherry"]

for i in fruits:
    print(f"I like {i}")

#prints all the letters in the string
for letter in "Python":
    print(letter)

# prints total of all the numbers in the list
numbers = [10, 20, 30, 40]
total = 0

for num in numbers:
    total = total + num # or total += num

print("Total sum:", total)

#range(0, 10, 2) generates numbers from 0 to 8 with step size 2
for i in range(0, 10, 2):
    print(i)


#Control Statements
#They help control loop behavior by skipping iterations, stopping loops, 
#Continue Statement: continue skips the current iteration and moves control to the next iteration of the loop.
for i in 'geeksforgeeks':
    if i == 'e' or i == 's':
        continue
    print(i)


#Break Statement: break immediately when a specified condition is met.
for i in 'geeksforgeeks':
    if i == 'e' or i == 's':
        break
print(i)


#enumerate() is used with a for loop to access both the index and the value of each item during iteration.
b = ["eat", "sleep", "repeat"]
for i, j in enumerate(b):
    print (i, j)


#we use nested for loops to print the multiplication tables of 2 and 3.
for i in range(2, 4):
    for j in range(1, 11):
        print(i, "*", j, "=", i * j)
    print()