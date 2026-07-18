#Static method and instance method 

class Employee:
    def __init__(self,name, position):
        self.name = name
        self.position = position

    def get_info(self):                 #instance method  each object that we create in this calss will have get_infor function method 
        return f"{self.name} = {self.position}"

    @staticmethod   #decorator
    def valid_position(position):
        valid = ["Manager", "Cook", "Janitor", "Cashier"]
        return position in valid

employee1 = Employee("Eugen","Manager")
employee2 = Employee("Squidward","Cashier")
employee3 = Employee("Spongebob","Cook")

print(Employee.valid_position("Cook"))  #for this static method no need to create any class it can be accised by just the name of the class only 
print(Employee.valid_position("Rocket Scientist"))    #it is not list in the list of valid so it will be false 

print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())