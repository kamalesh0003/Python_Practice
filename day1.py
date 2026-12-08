# This script provides a tiny task suggestion, displays product information, and demonstrates type casting in Python using prompt.

"""Choose a small task to make today a little easier."""

import random

tasks = [
	"Tidy one small area.",
	"Take a short stretch break.",
	"Write down your next step.",
	"Drink a glass of water.",
	"Step outside for a minute.",
]

print("Your tiny task:")
print(random.choice(tasks))

print("---------------------------------------------------------------------------------")

#variable declaration and display
pname = "monkey doll"
pid = "06"
pcost = "10000000"
pstatus = "available"
print("Product Name: ", pname)
print("Product ID: ", pid)
print(f"Product Cost :{pcost}")
print(f"Product Status :{pstatus}")

print("---------------------------------------------------------------------------------")

product = "webex"
vendor = "cisco"
price = "1000" 
ID = "001"

print(f"Product name is : {product}")
print(f"Vendor: {vendor}")
print(f"Price: {price}")
print(f"ID: {ID}")

print("---------------------------------------------------------------------------------")

#type casting
num_str = "123"
num_int = int(num_str)
print(f"String: {num_str}, Integer: {num_int}")

num_float = float(num_str)
print(f"String: {num_str}, Float: {num_float}")

num_bool = bool(num_str)
print(f"String: {num_str}, Boolean: {num_bool}")

print("---------------------------------------------------------------------------------")

#user_input
user_name = input("Enter your name: ")
print(f"Hello, {user_name}!")
print(type(user_name))
print("---------------------------------------------------------------------------------")

#write a python program with dynamic input with products.
product_name = input("Enter product name: ")
product_id = input(f"Enter {product_name} ID: ")
product_cost = input(f"Enter {product_name} cost: ")
product_status = input(f"Enter {product_name} status: ")

print(f"Product Name is: {product_name}")
print(f"Product ID is: {product_id}")
print(f"Product Cost is: {product_cost}")
print(f"Product Status is: {product_status}")
print("---------------------------------------------------------------------------------")

#type casting example with operators
a = '10'
b = '20'
print (a+b)
print (int(a)+int(b))
print (int(a)+float(b))
print (type(int(a)+float(b)))
print("---------------------------------------------------------------------------------")

#if else
if (input('')):
    print("yes")
else:
    print("no")

print("---------------------------------------------------------------------------------")

a = input("Enter port number: ")
if int(a) >= 5001 and int(a) <= 5999:
    print("Port name is CRM")
else:
    print("Port name is DemoApp")
print("---------------------------------------------------------------------------------")

login_name = input("Enter your name: ")
if login_name == 'root' or login_name == 'admin':
    a = input("Enter port number: ")
    if int(a) >= 5001 and int(a) <= 5999:
     print("Port name is CRM")
    else:
     print("Port name is DemoApp")
else:
    print("Access denied")

# print("---------------------------------------------------------------------------------")
# # task
# # write a python program:
# # read a shell name from <STDIN>
# # test input shell name is bash - initialize shell profile details
# #         |->initialize config filename /etc/bashrc
# # test input shell name is ksh - initialize shell profile file /etc/kshrc
# # test input shell name is csh - initialize shell profile file /etc/cshrc
# # |
# # default shell name is /bin/nologin  profile file /etc/profile
# #
# # display - shell name and profile name
# # -----------------------------------------------------------------------
shell_name = input("Enter shell name: ")
if shell_name == "bash":
    profile_file = "/etc/bashrc"
elif shell_name == "ksh":
    profile_file = "/etc/kshrc"
elif shell_name == "csh":
    profile_file = "/etc/cshrc"
else:
    shell_name = "/bin/nologin"
    profile_file = "/etc/profile"

print(f"Shell name: {shell_name}")
print(f"Profile file: {profile_file}")
print("---------------------------------------------------------------------------------")
# break - exit from loop
# continue - ignore the current iteration - move to the next step
# --------
# Task
# ----
# Write a python program use while loop
#  - initialize a pin Number (ex: pin = 1234)
#  - read a pin Number from <STDIN>
# #  - test with input pin and existing pin ->Break ->Success
# #
# #  - if a 3 attempts are failed - pin
pin = 1234
attempts = 0
while attempts < 3:
    input_pin = int(input("Enter pin: "))
    if input_pin == pin:
        print("Success")
        break
    else:
        print("Incorrect pin")
        attempts += 1
else:
    print("3 attempts failed - pin blocked")


#---------------------------------------------------------

# 2. Collection style loop  - for
# -----------------------------------
# for variable in inputCollection:
#          <code block>

# for in - keywords
# -------
for var in 'python':
  print('var value:',var)
  print('------------------')

#--------------------------------------------------
# Given string S = '123456789'
# Calculate sum of the S values (or) sum of digits
# -------------------------------------------------
S = '123456789'
sum_digits = 0
for digit in S:
    sum_digits += int(digit)
print("Sum of digits:", sum_digits)

#---------------------------------------------------
#string

string = "hello"
print(string[1:])
print(string[:4])
print(string[::2])
print(string[::-1])