# while loop
print("project 1")

num = int(input("enter a number:"))
i = 0
while i != num:
    print(i)
    i += 1

# simple addition calculator
print("project 2")

def addition(a,b):
    print("sum of",a,"and",b,"is:",a+b)

k = int(input("enter a number:"))
l = int(input("enter a number:"))
addition(k,l)    

# four function calculator
print("project 3")

def addition(a,b):
    print("sum of",a,"and",b,"is:",a+b)
def substraction(a,b):
    print("subtraction of",a,"and",b,"is:",a-b)
def multiply(a,b):
    print("multiplication of",a,"and",b,"is:",a*b)
def division(a,b):
    print("division of",a,"and",b,"is:",a/b)

gh = int(input("enter a number:"))
jh = int(input("enter a number:"))
ope = input("enter a operator for operation:")

if ope == "+":
    addition(gh,jh)
elif ope == "-":
    substraction(gh,jh)
elif ope == "*":
    if jh == 0:
        print("can not divide by Zero")
    else:    
       multiply(gh,jh)
elif ope == "/":
    division(gh,jh)
else:
    print("Invalid operator entered:",ope )


# menu deriven calculator

print("project 4")

def calculator():
   while True :
      print("---Menu---")
      print("1. Addition")
      print("2. Substract")
      print("3. Multiply")
      print("4. Division")
      print("5. Exit ")
      ch = int(input("Enter your number according to menu:"))

      if ch == 5:
          print("Calculator is Closing!!")
          break
      if ch in (1,2,3,4):
          try:
              num1 = float(input("Enter a number:"))
              num2 = float(input("Enter a number:"))
          except ValueError:
              print("Invalid input , Please enter a number in menu")
              continue
          if ch == 1:
              print("Result:",addition(num1,num2))
          elif ch == 2:
              print("Result:",substraction(num1,num2))   
          elif  ch == 3:
              print("Result:",multiply(num1,num2))
          elif ch == 4:
              if num2 == 0:
                  print("can not divide by zero")   
              else:
                  print("Result:",division(num1,num2))
   else :
       print("Invalid number selected:",ch) 

def addition(a,b):
    print("sum of",a,"and",b,"is:",a+b)
def substraction(a,b):
    print("substraction of",a,"and",b,"is:",a-b)
def multiply(a,b):
    print("multiplication of",a,"and",b,"is:",a*b)
def division(a,b):
    print("division of",a,"and",b,"is:",a/b)


calculator()


