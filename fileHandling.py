# this is the file handling in python
f = open('fileHandling_test.txt', 'r+') #open the file in read and write mode
#read the entire file
data = f.read()
print(data)

#write to the file
f.write('ye man I want also to fly in the sky')


#close the file
f.close()
