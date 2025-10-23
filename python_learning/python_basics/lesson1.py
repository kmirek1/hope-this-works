#this is a comment 
#they are notes for you as a programmer 
print("Hello, World!") #this line prints a message to the screen
# variables store informtaion for later use 
name = "Karissa Mirek" #storing a string in a variable 
age = 16 # storing an integer in a variable 
height = 5.4 # storing a float in a variable 
is_student = True 
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Is Student:", is_student)
#you can change variable values 
# concatenating strings is what we do to join 
# variables together for display
# its represented by the + symbol 
print("Hello, my name is " + name +", I am " +str(age)+ " years old, my height is " + str(height) + " feet, and it is " +str(is_student))
# f-strings are another way to format strings 
print(f"Hello, my name is {name}, I am {age} years old, my height is {height} feet, and it is {is_student}")
city = "Chicago"
food = "pizza"
school = "Hancock"
gpa = "4.0"
home = "West Lawn"
print(f"Hello, I am a student at {school}. I live in {home} which is in {city}. I have a {gpa} and my favorite food is {food}")