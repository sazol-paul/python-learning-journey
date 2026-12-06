#This is a single line comment

'''This is a example of multiline comment '''

#=====================================
#Python Syntax and Semantics
#=====================================

name = "sazol paul"
age = 20

print(name)
print(age)


#=============================
#Indentation
#=============================

#Python uses indentation to define blocks of code. Consistent use of spaces (commonly 4) or a tab is required.

age=20
if age>18:
  print(age)

print(age)  



print ("Hello World")


#===============================
#Line continuation
#===============================

Total = 1 + 2 + 3 + 4 + 5 + \
6 + 7 + 8

print(Total)


#==========================================
#Multiple statement on a single line 
#==========================================

x = 3 ; y = 7 ; z = x + y

print(z)


#=======================================
#Semantics in Python
#========================================

#Variable assignment

name = "sazol"
age = 20

print(type(name))
print(type(age))

#===========================
#Type inference
#===========================

variable = 10

print(type(variable))

variable = 10.11

print(type(variable))

variable = "sazol"

print(type(variable))

variable = True

print(type(variable))

#======================================
#Code example of indentation
#======================================

if True:
  
  print("Correct indentation")
  
  if False:
    
    print("This not print")
 
  print("This will print")
  
print("Outside the if block") 
