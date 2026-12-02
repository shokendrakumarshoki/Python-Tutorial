#While loop repeatedly executes a block of code as long as the given condition remains true. 
# When the condition becomes false, the line immediately after the loop in the program is executed.

count = 0
while (count < 3):
    count = count + 1
    print("While LooP")

#This loop prints numbers from 1 to 5
Num = 1

while Num <= 5:
    print(Num)
    Num += 1

#User Input Validation
password = ""

while password != "Hello_world":
    password = input("Enter the password: ")

print("Access granted!")


#Controlling Loop Flow (break and continue)
note = 0

while note < 10:
    note += 1
    if note == 4:
        continue  # Skips printing 4
    if note == 9:
        break     # Stops the loop completely at 9
    print(note)
