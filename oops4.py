class number:
     def __init__(self,n1,n2):
          self.num1 = n1
          self.num2 = n2
     def display(self):
        print("before swapping numbers:",self.num1,self.num2)



class swap_number(number):

    def swap(self):
        self.num1 , self.num2 = self.num2 ,self.num1 
        print("After swapping number: ",self.num1,self.num2)  



d1 = swap_number(12,13)
d1.display()
d1.swap()