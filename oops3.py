class Student:
    
    def display(self):
        print("Student Name:",self.name)
        print("Age:",self.age)
        print("Rollno:",self.rollno)
        
s1=Student()
s2=Student()

s1.name = input("enter  a name:")
s1.age = int(input(" enter the age:"))
s1.rollno = int(input("enter  the roll no.:"))

s2.name =  input("enter  a name:")
s2.age = int(input(" enter the age:"))
s2.rollno =  int(input("enter  the roll no.:"))

s1.display()
s2.display()
    