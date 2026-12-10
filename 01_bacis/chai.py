from hello_python import chalo
import math
import random

chalo("kolkata to haldia")

print(math.pi)

print(2**100)

print(random.random())

print(random.choice([1,2,3,4,5]))

username = "santanu"
print(len(username))

print(username[0])

# username[0]="A"  # This will raise an error because strings are immutable in Python
print(username[-1])  # This will print the last character of the string

print(username[1:4])  # This will print characters from index 1 to 3

# print(dir(username))  # This will print all the attributes and methods of the string object  

mylist=[123,'chai',3.14]
print(mylist)  # This will print 123

print(mylist[1])  # This will print 'chai'

print(len(mylist))

myDict={"name":"santanu","age":30,"city":"kolkata"}
print(myDict["name"])  # This will print 'santanu'

myTup=(1,2,3)
print(myTup[0])  # This will print 1
