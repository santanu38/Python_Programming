
# repr('chai')
# str('chai')
# print('chai')

import math
import random
from decimal import Decimal

print(math.floor(3.7))  # This will print 3
print(math.floor(-3.5))  # This will print -4

# trunc ,towrds zero
print(math.trunc(2.8))  # This will print 2
print(math.trunc(-2.8))  # This will print -2

print(9999999999999999999+1)  # This will print 10000000000000000000
print(99999999999999999*2.1)  # This will print 2.0999999999999998e+20

print(2+1j)  # This will print (2+1j)
print((2+1j)*3)  # This will print (6+3j)

print(0o20)  # This will print 16,octal representation
print(0xff)  # This will print 32,hexadecimal representation
print(0b1010)  # This will print 10,binary representation

print(oct(16))  # This will print 0o20,octal representation
print(hex(32))  # This will print 0x20,hexadecimal representation
print(bin(10))  # This will print 0b1010,binary representation

print(int('64',8))
print(int('64',16))
print(int('1000',2))

print(random.random())  # This will print a random float between 0.0 to 1.0
print(random.randint(1,10))  # This will print a random integer between 1 to 10

l1=['lemon','ginger','sugar','water']
print(random.choice(l1))  # This will print a random element from the list l1
random.shuffle(l1) # This will shuffle the list l1 in place
print(l1)  # This will print the shuffled list l1

print((0.1+0.1+0.1)-0.3)
print(Decimal('0.1')+Decimal('0.1')+Decimal('0.1')-Decimal('0.3'))  # This will print 0.0

setone={1,2,3,4,5}
print(setone & {1,3})  # This will print {1, 3},intersection of two sets)
print(setone | {1,3})  # This will print {1, 2, 3, 4, 5},union of two sets)
print(setone-{1,2,3,4,5})  # This will print set(),difference of two sets)
print(type({}))  # This will print <class 'dict'>,empty dictionary