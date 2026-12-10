class Car:
    total_car=0;
    def __init__(self ,brand,model):
        self.__brand=brand
        self.__model=model
        Car.total_car +=1

    def get_brand(self):
        return self.__brand + " !"

    def fullname(self):
        return f"{self.__brand} {self.__model}"
    def fuel_type(self):
        return "Petrol or Diesel"
    
    @staticmethod
    def general_description():
         return "Cars are used for transport"

    @property
    def model(self):
         return self.__model
         

    
    


class ElectricCar(Car):
    def __init__(self,brand,model,battery_size):
        super().__init__(brand,model)
        self.battery_size=battery_size

    def fuel_type(self):
            return "Electrical Charge"


# safari=Car("Tata","safari")
# safari.model="city"
# safari.brand="santu"
# print(safari.model())

# print(safari.fuel_type())
# print(Car.general_description())
# print(safari.general_description())
# my_tesla=ElectricCar("Tesla","Model S","85khw")

# print(isinstance(my_tesla,Car))
# print(isinstance(my_tesla,ElectricCar))

# print(my_tesla.brand)
# print(my_tesla.get_brand())
# print(my_tesla.fuel_type())
# print(Car.total_car)


# print(my_tesla.fullname())
# print(my_tesla.battery_size)
# my_car=Car("Toyota","Corolla")

# print(my_car.brand)
# print(my_car.fullname())

# my_new_car=Car("Tata","Safari")

# print(my_new_car.model)

class Battery:
     def battery_info(self):
          return "this is battery"

class Engine:
     def engine_info(self):
          return "this is engine"

class ElectricCarTwo(Battery,Engine,Car):
     pass

my_new_tesla=ElectricCarTwo("Tesla","Model s")

print(my_new_tesla.battery_info())
print(my_new_tesla.engine_info())