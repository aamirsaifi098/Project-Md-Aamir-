'''print("hello world") 
if 5 > 2:
    print("five is greater than two")

print("hello")
x = 5
y = 3
print(x+y)
print(x-y)
print(x*y)
print(x/y)
#how to comment 
#cbxcjkbsdbc
#;klvhsdjovgvbsvlskdbvs
#VARIABLE TYPES ::
x = 69
y = "hello"
print(type(x)) 
print(type(y))


x = 4.9
print(type(x))

#BOOLIAN
x = 5
y = 4
print(bool(x + y))
print(bool(x))



my_var = 40
print(my_var)


x,y,z = "40","50", "60"
x = "40","50", "60" #it works as array
print(x)


fruits = ["apple", "banana","cherry"]
x=y=z = fruits
print(type(x))
print(x)


fruits = [2,3,4,5,6]
print(type(fruits))


x = "good"
y = "is"
z = "python"
print(z,y,x)

x = "good"
def my_function():
    print("python is "+x)
    my_function()

my_list = ["apple","banana",1,3,5,7]

my_list[2:5]="abc"

print(my_list)



my_list= [1,2,4,5,6]

my_list.insert(2,3)
print(my_list)

my_list.insert(2,"add any word")
print(my_list)
my_list.append("add in last")
print(my_list)
my_list.remove("add any word")
print(my_list)

list1 = [1,2,3]
list2 = [4,5,6]

list1.extend(list2)
print(list1)

list3=[1,2,3,"apple",4,5]
list3.pop(3) #pop means remove
print(list3)

list3.clear()
print(list3)
list3= ["hello"]
print(list3)
list3.append(1)
print(list3)

# loops list 
list1=[1,2,3,4,4,4,5,6]
for x in list1:
    print(x)

    #for x in range(5):
     # print(x)

    #for x in range(1,4,6):
     # print(x) 
     

     #NESTED FOR LOOP
     # for x in range(1,4):
     # for j in range(1,3):
        #print(f"i={i},j={j}")

    word = "python" 
    for letter in word:
      print(letter)


#sort 
list = [2,5,1,4,8]
list.sort() #asscending order 
print(list)
list.sort(reverse=True) #desscending order
print(list)


text ="hello Python"
print(text.upper())
print(text.lower())
print(text.strip())
print(text.replace("Python", "world"))
print(text.split())


# format string
name = "Alice"
age = 20
print(f"my name is {name} and i am {age} years old")

name = "Bob"
age = 25
print(f"my name is {name} an dim {age} years old")
  

  #using % formatting (older method)
name = "Charlie"
age = 30
print("my name is %s and i am %d years old." %(name , age))

#assing operrator

x = 5
x-= 2
print(x)
x+= 3
print(x)
x/= 2
print(x)
x%= 2
print(x)
x**= 2
print(x)
x//= 2
print(x)



#comparisosn operators
x = 10
y = 7

print(x>y)
print(x==y)
print(x<y)
print(x>=y)
print(x<=y)
print(x!=y)


#logical operator 
x = 5
print(x > 3 and x < 10)
print(x > 3)


#identity operator
x = [1,2,3]
y = x 
z = [1,2,3]
print(x is y)
print(x is z)

# Python Tuples
# A tuple is an orderd collection of items , similar to a list , but cannot be change 
number = (1,2,3,4,5)
print(number)


# python sets {}
colors = {"red", "green", "blue"} 
print(colors)
# Adding elements 
colors.add("yellow")
print(colors)
#Removing elements
colors.remove("green")
print(colors)
# Iterating through set 
for color in colors:
    print(color)



#data types
x = 5
print(type(x))

x = "5.6"
print(type(x))

x = "good"
print(type(x))

x = 5.6
print(type(x))



#list 
my_list = ["apple", "banana"]
print(type(my_list))
print(my_list)

print(len(my_list))

my_list = ["apple", "banana", "cherry", "khfhgxg", "jhcfhgcx", "hvjhccg"]
print(my_list[0])
print(my_list[0:2])
print(my_list[0:1 ])
print(my_list[-4:-1])


def my_function():
 global x
x = " good"
my_function()
print("python is" + x)



# creating dictonary 
student = {"name":"aamir", "age":"19","grade":"A"}
print(student)
print(type(student))

#accessing Values
print(student["name"])
print(student["age"])

#adding/ updating value 
student ["age"] =21
student ["city"] = "Gurgoan:"
print(student)

# removing items
student.pop("grade")
del student["city"]
print(student)




#Iterating through 
for key, value in student.items():
    print(key,":",value)



age = 20 


if age >= 18:
 print("you are eligible to vote.")
else:
 print("you are not eligible for vote")
 
age = 17
if age < 18:
 print("you are not eligivble for vote ")
else:
 print("you are eligible for vote")

#tHE IF...ELIF....ELSE STATEMENT
marks = 85

if marks >= 90:
   print("Grade A+")
elif marks >= 75:
   print("Grade A")
elif marks >= 60:
   print("Grade: B")
   
else:
 print("Grade C")



#SHORT HAND IF
x = 10
if x > 5: print("x is greater than 5")


# NESTED IF
x = 15
if x > 10:
  print("x is greater than 10")

  if x > 20:
    print("x is also greater than 20")

  else:
    print("x is not greater than 20")



x = 15
if x%2==0:
  print("x is a even number ")
else:
   print("x  is a odd number")


#NESTED LOOP

for i in range (1,4):
  for j in range (1,3):
    print(f"i={i},j={j}")'''


# print all the numbers from 1 to 20 using a loop.
for i in range (1,21):
 print(i)

#print all the numbers less than 30 using range()

for num in range (2,30,2):
  print(num)

  #iterate over a list of your favourite color and print each one

 # colors = ("red","blue","pink","white")
  #for favourite in colors:
   ##print (favourite)




# FUNCTIONS 
#syntax
#def function_name():

def greet():
  print("hello, python!")
greet() 

#functions with parameter 
#def function_name(parameter1,parameter2):

def greet(name):
  print(f"hello,{name}!")
greet("Alice")
greet("Bob")

# function with return values
def add(a,b):
  return a*b
result = add(5,3)
print(result)



#function with default parameter 
def greet(name="student"):
  print(f"hello,{name}!=")
greet()
greet("Alice")


# scope of variable
x = 10

def my_func():
  y = 5
  print("inside",x,y)
my_func()
print("outside",x)

#write a function greet () that prints "hello!"
def greet(name = "hello!"):
  print(f"{name}")
greet()

#write a function that adds two numbers and return the result
def add(x,y):
  return x+y
result = add(5,5)
print(result)

# write a function that demonstrate local and global variables.
def function():
  global x
x = "shawa shawa"
function()
print("balle balle te" +x)


#OOPs object oriented programme
 # CLASS nad OBJECT     

 #class
class Car:
    def __init__(self, brand, color):
      self.brand = brand 
      self.color = color

    def drive(self):
     print(f"{self.color}{self.brand} is driving  🏎️")

#object
car1=Car("BMW ","BLACK ")
car2=Car(" Tesla","While")

car1.drive()
car2.drive()
  


# PYTHON ARRAYS 
#USING array Modules

import array
#create an array of integers
numbers = array.array('i',[1,2,3,4,5])
print(numbers)

# 2. Accessing Array Elements
print(numbers[0])
print(numbers[3])


#RANDOM NUMBERS IN NumPY
# generate random numbers or float in numpy

from numpy import random
x = random.rand()             # or x = random.randint(100)  /for integer value 
print(x)
print(type(x))



# GENERATE RANDOM ARRAY

'''[54] # 0-D array
[1,2,3,4] # 1-D array

[[1,2,3]  # 2-D array
 [4,5,6]]

[[[1,2,3]    # 3-D array
  [4,5,6]]
  [[7,8,9]
   [5,3,6]]]'''

# 1-D array
from numpy import random
x = random.randint(100,size=(5))
print(x)

#2-D array
from numpy import random
x = random.randint(100,size=(3,5))
print(x)

# 3-D array
x = random.randint(100,size=(3,5,6))
print(x)

# 4-D array
x = random.randint(100,size=(2,2,3,5))
print(x)


# GENERATE RANDOM NUMBERS FROM ARRAY

from numpy import random
x = random.choice([3,4,5,8,7], size = (5))
print(x)

#--------------------------------------------------------------------   PANDAS   ----------------------------------------------------------------
 
import pandas as pd


data = [10,20,30,40]
s = pd.Series(data)
print(s)

# DATA FRAMES
import pandas as pd
data = {
  "Name":["Alice","Bob","Charlie","David"],
  "Age":[24,27,22,32],
  "City":["Delhi","Mumbai","Chennai","Kolkata"]
  }

df = pd.DataFrame(data)

print(df)

# from a NumPy Array

import numpy as np 
arr= np.array([1,2,3,4,5])
a = pd.Series(arr)
print(s)

# from a dictonary

data = {"Math":90,"Science":85,"English":78}
s = pd.Series(data)
print(s)

import pandas as pd
df = pd.read_csv("data analytics\shopping_behavior_updated (1).csv")
print(df.head())
print(df.tail)














