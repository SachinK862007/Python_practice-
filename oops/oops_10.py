# Nested class

class Company:

    class Employee:
        def __init__(self, name, position):
            self.name = name
            self.position = position

        def details(self):
            return f"{self.name} {self.position}"

    def __init__(self, cname):
        self.cname = cname 
        self.employee = []

    def add(self, name, position):
        new_employee = self.Employee(name, position)
        self.employee.append(new_employee)

    def list_employee(self):
        return [employee.details() for employee in self.employee ]


company1 = Company("Open claw")
company2 = Company("Black Rock")
print(company1.cname)


company1.add("Eugeen", "manager")
company1.add("Spungbob", "Cook")
company1.add("Spiro", "Coder")

company2.add("Sheldon", "Manager")
company2.add("Karen", "Assistant")


for e in company1.list_employee():
    print(e)

print()

print(company2.cname)
for e in company2.list_employee():
    print(e)

print()

employee = Company.Employee("John", "chef")

print(employee.details())