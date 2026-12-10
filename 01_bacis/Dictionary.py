
chai_type={"Masala":"Spicy","Green":"Healthy","Black":"Strong"}
print(chai_type["Masala"])

print(chai_type.get("Green"))

chai_type["Green"]="Fresh"
print(chai_type)

for chai in chai_type:
    print(chai,"->" ,chai_type[chai])

for key ,value in chai_type.items():
    print(key,"->",value)

if "Black" in chai_type:
    print("I Hava a black tea")

print(len(chai_type))  # This will print '3',the length of the dictionary is 3

chai_type["Early Grey"]="Citrus"
print(chai_type)  # This will print {'Masala': 'Spicy', '

chai_type.pop("Early Grey")
print(chai_type)  # This will print {'Masala': 'Spicy', '
del chai_type["Green"]
print(chai_type)  # This will print {'Green': 'Fresh', 'Black':

chai_type_copy=chai_type.copy() # This will create a copy of the dictionary 'chai_type' with new reference
chai_type_copy["Black"]="Bitter"
print(chai_type_copy)  # This will print {'Masala': 'Spicy', 'Black': 'Strong'},the value of the key 'Black' is not changed

tea_shop={
    "chai":{"Masala":"Spicy","Green":"Healthy","Black":"Strong"},
    "snacks":{"Samosa":"Crispy","Pakora":"Crunchy","Bhel":"Tangy"}
}
print(tea_shop)

print(tea_shop["chai"]["Masala"])  # This will print 'Spicy',the value of the key 'Masala' in the dictionary 'chai' is printed

squared_nums={x:x**2 for x in range(6)}
print(squared_nums)  # This will print {0: 0, 1: 1, 2: 4, 3: 9, 4: 16, 5: 25},the square of numbers from 0 to 5
squared_nums.clear()  # This will clear the dictionary 'squared_nums'
print(squared_nums)  # This will print {},the dictionary 'squared_nums' is cleared

keys=["Masala","Green","Black"]
default_value="Delicious"
new_dict=dict.fromkeys(keys,default_value)  # This will create a new dictionary with keys from the list 'keys' and default value 'Delicious'
print(new_dict)  # This will print {'Masala': 'Delicious', 'Green': 'Delicious', 'Black': 'Delicious'},the new dictionary is printed
values=["Spicy","Healthy","Strong"]
new_dict2=dict.fromkeys(keys,values)  # This will create a new dictionary with keys from the list 'keys' and values from the list 'values'
print(new_dict2)  # This will print {'Masala': ['Spicy', '

new_dict3=dict(zip(keys,values))  # This will create a new dictionary with keys from the list 'keys' and values from the list 'values'
print(new_dict3)  # This will print {'Masala': 'Spicy', 'Green': 'Healthy', 'Black': 'Strong'},the new dictionary is printed