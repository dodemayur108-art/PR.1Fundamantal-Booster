import datetime

print("wellcome to the interactive personal data collector!")

name = input("enter your name:")
age  = int(input("enter your age:"))
height = float(input("enter your height:"))
favnumber = int(input("enter your favnumber:"))
current_year = datetime.datetime.now().year
birth_year = current_year - age

 
print("Thank you! hear is the information we colleted:")
print("name: ", name, "(type:", type(name),",memory address:",id(name),")")
print("age:",age,"(type:",type(age),"memory address:",id(age),")")
print("height:",height,"(height:",type(height),"memory address:",id(height),")")
print("favnumber:",favnumber,"(favnumber:",type(favnumber),"memory address:",id(favnumber),")")
print(f"your birth year is approximately:{birth_year} (based on your age of {age})\n")
print("Thank you for using the personal Data collecter. Goodbuy!")



