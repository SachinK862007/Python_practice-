#  Class methods "allow the operations related to class itself "

class Student:

    count = 0 
    total_gpa = 0

    def __init__(self,name,gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.total_gpa += gpa

    #instant method
    def get_info(self):
        return f"{self.name} {self.gpa}"

    @classmethod
    def get_count(cls):
        return f"Total of the students: {cls.count}"
    
    @classmethod
    def avg(cls):
        if cls.count == 0:
            return 0
        else:
            return f"Average GPA = {cls.total_gpa / cls.count}"


student1 = Student("SK", 5.4)
student1 = Student("Pandai", 3.2)
student1 = Student("Sing", 4.4)
student1 = Student("Depak", 6.0)

print(Student.get_count())
print(Student.avg())
