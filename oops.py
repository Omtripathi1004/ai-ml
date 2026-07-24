class Student:
   def __init__(self,nm,ag):
       self.Name = nm
       self.Age = ag

   def display(self):
        print("wellcome")
        print("Student's Name :",self.Name)
        print("Student's Age :",self.Age)


class DataScience(Student):
    def __init__(self,nm,ag,mk,sj):
      super().__init__(nm,ag)
      self.Marks = mk
      self.Suject = sj
    
    def study(self) :
        print("Studying")
        print("Student's Marks :",self.Marks)
        print("Student's Subject :",self.Suject)

s1 = DataScience("om",22,87,"Maths")
s2 = DataScience("raj",45,91,"Science")
s1.display()
s1.study()
s2.display()
s2.study()         




