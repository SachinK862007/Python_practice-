#Class variables "which are diclared inside the class and not inside the function like class_year and num which are shared in the entire code "
class student:
    class_year = 2026       #class variables
    num = 0 

    def __init__(self, name, age):
        self.name = name
        self.age = age
        student.num += 1
    def inf(self):
        print(f"Name = {self.name}")
        print(f"Age = {self.age}\n")

student1 = student('BoB', 20)
student2 = student('sk', 19)
student3 = student('Hagry', 35)

#for this loop acissing

#stud = [student1, student2, student3]

#for s in stud:
#    print(s.name)
#    print(s.age,)
#    print(s.class_year)

#manual acissing of the class

print(f"My graduation Year = {student.class_year} has {student.num} Students")
student1.inf()  #usinf the inf functon to reduce code complexity 
student2.inf()
student3.inf()

#if there is no inf function that user created u have to use the following commands 
#print(student1.name)
#print(student2.name)
#print(student3.name)
#and so on for the age also 
