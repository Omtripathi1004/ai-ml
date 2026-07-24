class Employee:

    def salarys(self):
        self.salary = 20000
        self.age = 22

e1= Employee()
e1.salarys()
print(e1.salary)
print(e1.age)


class Student:
    
    def display(self):
        print("Student Name:",self.name)
        print("Age:",self.age)
        print("Rollno:",self.rollno)
        
s1=Student()
s2=Student()

s1.name = "Sneha"
s1.age = "33"
s1.rollno = "66"

s2.name = "Seha"
s2.age = "38"
s2.rollno = "43"

s1.display()
s2.display()
    