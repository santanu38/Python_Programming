
tea_variety=["black","green","herbal","olong"]
print(tea_variety)
print(tea_variety[0])  # This will print 'black',the first element of the list
print(tea_variety[-1])  # This will print 'green',the second element of the list
print(tea_variety[1:3])  # This will print ['green', 'herbal'],the second and third elements of the list
tea_variety[1]="white"
print(tea_variety)  # This will print ['black', 'white', 'herbal', 'olong'],the second element of the list is changed to 'white'
tea_variety[1:2]=["Lemon"]
print(tea_variety)  # This will print ['black', 'Lemon', 'herbal', 'olong'],the second element of the list is changed to 'Lemon'
tea_variety[1:3]=["Mint","Ginger"]
print(tea_variety)  # This will print ['black', 'Mint', 'G
tea_variety.append("Masala")
print(tea_variety)  # This will print ['black', 'Mint', 'G
print(tea_variety.pop())  # This will print 'Masala',removes the last element of the list
print(tea_variety)  # This will print ['black', 'Mint', 'Ginger'],the last element of the list is removed
print(tea_variety.remove("Mint"))  # This will print 'Mint',removes the second element of the list
print(tea_variety)  # This will print ['black', 'Ginger'],the second element of the list is removed
tea_variety.insert(1,"Lemin")
print(tea_variety)  # This will print ['black', 'Lemin', 'Ginger'],the second element of the list is changed to 'Lemin'

tea_variety_copy=tea_variety.copy() # This will create a copy of the list 'tea_variety' with new reference
tea_variety_copy[1]="White"
print(tea_variety)  # This will print ['black', 'Lemin', 'Ginger'],the second element of the list is not changed
print(tea_variety_copy)  # This will print ['black', 'White', 'Ginger'],the second element of the list is changed to 'White'

print(range(10))  # This will print 'range(0, 10)',the range of numbers from 0 to 9

squared_Nums=[x**2 for x in range(10)]
print(squared_Nums)  # This will print [0, 1, 4, 9, 16, 25, 36, 49, 64, 81],the square of numbers from 0 to 9
cubed_Nums=[x**3 for x in range(5)]
print(cubed_Nums)  # This will print [0, 1, 8, 27, 64],the cube of numbers from 0 to 4