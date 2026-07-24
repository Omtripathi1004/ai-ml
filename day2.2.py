# add two numbers
print("program 1")
def addition(a,b):
    print("sum of",a,"and",b,"is:",a+b)
numi = int(input("Enter a number:"))   
vac = int(input("Enter a number:")) 
addition(numi,vac)

# square of number
print("program 2")
def square_num(a):
    sqre = a*a
    print(sqre)

num3 = int(input("enter a number:"))
square_num(num3)

# even or odd numbers

print("program 3")

def numbers(num):
    if num % 2 == 0:
        print("Number is a ever number:",num)
    else:
        print("Number is a odd number:",num) 

unum =int(input("Enter a number :"))  
numbers(unum) 

# student's name

print("program 4")
listn = []
def name(list):
    for k in list:
        print(k)

num4 = int(input("Enter a number of student:"))
for i in range(0,num4):
    Name = input("Enter the names of students:")
    listn.append(Name)    
name(listn)    

# avearage number 

print("program 5")

def average(n1 , n2,n3):
    sum = n1 + n2 + n3
    count = 3
    avg = sum/count
    print("average is ",avg)

n1 = int(input("Enter a number :"))  
n2 =  int(input("Enter a number :"))
n3 =  int(input("Enter a number :"))    
average(n1,n2,n3)      
