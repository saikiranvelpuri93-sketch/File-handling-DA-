'''

FIle Handling:

File handling is the process of creating, reading, writing, updating and deleting files using

a programing language.

using 'Open' Function

open("filename.ecxtension","mode")



Modes-Description:     

1) r - Read
2) w - Write
3) x - Create a new file
4) rb - Read binary
5) wb = Write binary
'''


# Reading the file

temp = open("sample.txt","r")

print(temp.read()) # print(temp.readline())

# writing the file

temp2 = open("sample.txt", "w")

temp2.write("hello from Hyderabad")

# creating a file

file = open("sample2.txt","x")




