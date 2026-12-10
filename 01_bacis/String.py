chai='masala chai'
slice_chai=chai[0:6]
print(slice_chai)  # This will print 'masala'

num_list='0123456789'
print(num_list[:])
print(num_list[:3])  # This will print '012')
print(num_list[3:])

print(num_list[::2])  # This will print '02468',every second character
print(num_list[1:7:2])  # This will print '135', every second character from index 1 to 6
print(num_list[::-1])  # This will print '9876543210',reversed string

name='Santanu Jana'
print(name.upper())  # This will print 'SANTANU JANA'
print(name.lower())  # This will print 'santanu jana'

name='   santnau jana   '
print(name.strip())  # This will print 'santnau jana',removes leading and trailing whitespace

chai='Lemon Tea'
print(chai.replace('tea','Chai'))  # This will print 'Lemon Chai',replaces 'Tea' with 'Chai'
chai='lemon ,ginger ,masala ,mint'
print(chai.split())
print(chai.split(', '))  # This will print ['lemon ', 'ginger ', 'masala ', 'mint'],splits the string by comma
chai_1='lemon tea tea tea'
print(chai_1.count('tea'))  # This will print 3,counts the occurrences of 'tea' in the string

chai_type="Masala"
quantity=2
order="I ordered {} cups of {} chai."
print(order)
# order.format(quantity,chai_type)
print(order.format(quantity,chai_type))  # This will print 'I ordered 2 cups of Masala chai.'
chai_variety=["Lemon","Masala","Ginger"]
print(chai_variety)
print("".join(chai_variety))
print(" ".join(chai_variety))

chai_ex="Masala Chai"
for char in chai_ex:
    print(char)  # This will print each character of the string 'Masala Chai' on a new line