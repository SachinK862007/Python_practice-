#Class and objects "objects are def part" creatin and using od attrabutes "attrabutes are nothing but the  self things defined inside the init function"
class car:
    def __init__(self, year, model, cost, colour):
        self.year = year
        self.model = model
        self.cost = cost
        self.colour = colour
    def feature(self):
        print(f"model = {self.model} ")
        print(f"year = {self.year}")
    def Car(self):
        print("cost = ",self.cost)
        print("color =",self.colour)

car1 = car(2007, 'Mustang', 6000.75, 'Red')
car2 = car(1986, 'Supra', 12000.56, 'Orange')
car3 = car(2020, 'Corvet', 8625.22, 'Red')
car
#car1.feature()
#car1.Car()

#list of cars
cars = [car1, car2, car3]

#appending example of the list
car4 = car(2023, 'Camaro', 10000.00, 'Black')
cars.append(car4)

#list printing example
for i in range(len(cars)):
    print(f"car{i+1}",end = " ")

print("\n")

print("Items in this list:", len(cars),"\n")
for x in cars:
    x.feature()
    x.Car()
    print()
