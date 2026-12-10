# lambda - unnamed function
# list comprehension - list append operation
# |
# generator
# ---------
# |-> function returns an iterator
#                             |-> 1. next(obj)...StopIteration
#                             | <or>
#                             |-> 2. using for loop
#                             | <or>
#                             |-> 3. type cast to list -> list(obj)

def f1():
  yield 10
  yield 10+20
  yield "D1","D2"
  yield "D1",["F1","F2"],["F3","F4"]

print(type(f1))
print(type(f1()))
genObj = f1()
print(next(genObj))
print(next(genObj))
print(next(genObj))
print(next(genObj))

genObj = f1()
for var in genObj:
  print(var)
genObj = f1()
list(genObj)
# map(function,collection) ->generator
list(map(lambda a:a+100,[10,20,30,40,50]))
list(map(lambda a:a,open('emp.csv')))
list(map(lambda a:a.split(','),open('emp.csv')))
import pandas as pd
pd.read_csv('emp.csv')
df = pd.read_csv('emp.csv')
df[['ename','ecity']]
df = pd.read_csv('emp.csv')
df.loc[1:5] # from 1st row to 5th row
df = pd.read_csv('emp.csv')
df.loc[1:5][['ename','ecity']]
#--------------------------------------------------------
print("--------------------------------------------------------")
# OOPs
# -------
# class
# object
# methods
# inheritance

# class - type
# attributes

# python user defined class is mutable
#                             ---------
# using className - we can access class attributes
#
class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(type(product))
print(type(int),type(float),type(list),type(bool))
print(product.pid)
print(product.pcost,product.pstatus)
#----------------------------------------------------------
print("--------------------------------------------------------")
class product:
  pid = 101
  pcost = 990.32
  pstatus = True

print(product.pid)
product.pid = 505 # we can modify an existing attribute - value
print(product.pid)
product.new_attr = "New Attribute" # we can add a new attribute to the class
print(product.new_attr)

class box:
  box_id = 105

print(box.box_id) # 105

box.box_id = 505
print(box.box_id) # 505

box.box_id = 'B123'
print(box.box_id) # 'B123'
print(box.box_id) # 'B123'
print("--------------------------------------------------------")

class product:
  pcost = 100.0
  def f1(self,pc):
    print("B:",self.pcost) # 100.0
    self.pcost = pc # self.pcost =500

obj1 = product()
print("A:",obj1.pcost)   # 100.0
obj1.f1(500) # f1(obj1,500)
print("C:",obj1.pcost)   # 500

print("--------------------------------------------------------")

class Enrollment:
  emp_name = ''
  emp_DOB = ''
  emp_Bgroup = ''
  def initialization(self,en,edb,ebg):
    self.emp_name = en
    self.emp_DOB = edb
    self.emp_Bgroup = ebg
    print('Enrollment is done')
  def display(self):
    print(f'Emp name is:{self.emp_name}')
    print(f'DOB:{self.emp_DOB} ')

e1 = Enrollment()
e1.initialization('Anu','1st Jan','A+')

e2 = Enrollment()
e2.initialization('Leo','2nd Feb','O+')

e1.display()
e2.display()
#----------------------------------------------------
print("--------------------------------------------------------")

# Task
# -------
import time

class product_test:
  def __init__(self,vName,vGST):
    self.vName = vName
    self.vGST = vGST
    print(f'Vendor - {self.vName} Enrollment is Done')
  def billing(self,pName,pCost=0.0,pQty=0):
    self.pName = pName
    self.pCost = pCost
    self.pQty = pQty
    self.total = self.pCost * self.pQty
    self.tax = self.total * 0.18
    self.gs = self.total + self.tax
    with open('product_info.log','a') as wobj:
      wobj.write(f'Vendor:{self.vName}\t GST:{self.vGST}\t')
      wobj.write(f'Product:{self.pName}\t BillingCost(include GST):{self.gs}\t')
      wobj.write(f'Billing date:{time.ctime()}\n')

vobj1 = product_test('KLabs','GST123')
vobj1.billing('switch',1000,3)
vobj1.billing('router',1250.32,6)
vobj1.billing('SANdevices',5000,2)
vobj2 = product_test('KeySights','GST423')
vobj2.billing('router',500,8)
vobj1.billing('pX',4000,7)
vobj2.billing('SANdevices',3500,5)
#-----------------------------------------------------------
print("--------------------------------------------------------")
# Inheritance
# --------------
# ISA

class product:
  pname = 'pX'

class customer:
  cname = 'cusA'

objP = product()
print(objP.pname)

# objP.cname # AttributeError: 'product' object has no attribute 'cname'

objC = customer()
print(objC.cname)
#objC.pname AttributeError: 'customer' object has no attribute 'pname'
# class childName(ParentClass):  Vs    def functionName(arguments):
# -----  =======  -----------         ---- ============ ----------
#
class product:
  pname = 'pX'

class customer(product): # single inheritance
  cname = 'cusA'

Cobj = customer()
print(Cobj.pname,Cobj.cname)
class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)
class product:
  pname = 'pX'
  pid = 'P123' # product ID

class customer(product): # single inheritance
  cname = 'cusA'
  pid = 45 # pin number
  var = product.pid # we can access parent class attribute

Cobj = customer()
print(Cobj.pname,Cobj.cname)
print(Cobj.pid)
print(Cobj.var)
class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def report(self):
    print('Customer repot')

Cobj = customer()
Cobj.display()
Cobj.report()
class product:
  def display(self):
    print('display product details:-')

class customer(product):
  def display(self):
    print('display customer details:-')

Cobj = customer()
Cobj.display()
Cobj.display()

# Example product definition
# ---------------
class product:
  def __init__(self):
    print('display product details:-')

# Inheritance from the ab module
# --------------------
import ab
class customer(ab.product):
  def display(self):
    print('display customer details:-')
#--------------------------------------------
Cobj = customer()
Cobj.display()
class Pa:
  pass

class Pb():
  pass

class C1(Pa,Pb): # multiple inheritance
  pass
class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass
# --------------- Multilevel inheritance
class Product:
  pass

class Customer(Product):
  pass

Customer.__mro__
class Pa:
  pass
class Pb(Pa):
  pass
class Pc(Pb):
  pass

Pc.__mro__

# Decorator
# -------------
# WebDeveloper -------------> cusA
# Home AboutUs products Contactus  ---> live
# |
# after 3 months
# Home AboutUs products news Contactus  ---> live
#                |->P1   |->City1
#                        |->City2
# ...
#

def f1(arg):
  def f2(*args,**kwargs):
    arg()
  return f2

def app1():
  print("<h1>App1 features</h1>")

app1=f1(app1)
app1()
@f1
def app2():
  print("This is App2 features")

app2()
'''
app1 = f1(app1)
app1()
'''

# Exception Handling
# ----------------------
# 1. Syntax Error - not following python rules
# 2. Logical Error - following python rules - Exception <===

# try:
#   <code-monitoring>
# except <Exception>:
#   <Handle the error>
# else:
#   <there is no error>
# finally:
#   <always running>
# -----------//keywords
print("Test-1")
print("Test-2")
print("Test-3")
var = 120
try:
    print(VAR)
except Exception as eobj:
    print(eobj)
else:
    print(var+100)
finally:
    print(f'Var value is:{var}')
print("Test-4")
print("Test-5")
try:
    fobj = open('invalidFile','r')
except Exception as eobj:
    print(eobj)
else:
    for var in fobj: # generator
        print(var)

print("End of the line")

try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')

try:
  login_name = input('Enter a login name:')
  if(login_name != 'root'):
    raise ValueError('Sorry your not a root user')
except Exception as eobj:
  print(eobj)
else:
  print('Login is Success')

import logging
# help(logging.basicConfig)
logging.basicConfig(filename='app.log',level=logging.INFO)
logging.info('Operation is done')
import logging

logging.basicConfig(
    filename='pin_history.log',
    filemode='a',
    level=logging.INFO,
    format='%(levelname)s %(asctime)s %(message)s',
)

pin = 1234
count = 0
while(count < 3):
    count = count + 1
    p = input('Enter a pin Number:')
    if(int(p) == pin):
        logging.info(f'Success pin is matched - {count}')
        print(f'Success - pin is matched - {count}')
        break
    else:
        logging.warning(f'Failed - User input pin {p} is not matched')

if(int(p) != pin):
    print('Sorry your pin is blocked')
    logging.error('Sorry your pin is blocked')