from pathlib import Path

log_folder = Path(__file__).parent.joinpath('file')
r1_path = log_folder.joinpath('r1.log')
r2_path = log_folder.joinpath('r2.log')

#Recap - dict
d = {'K1':'V1','K2':'V2'}
# dictname.get(inputKey) -> Value / None
# -----------------------------------------
print(d.get('K1'))
print(d.get('k1'))
print(d.get('k1','Default Value'))  # get with default value if key not found
d.setdefault('K3','V3')
print(d)
for var in d:
  print(var,end=' ') # get list of keys

# <or>
# dictname.keys() -> list of keys
d.keys()
print(d.values())
print(d.items())
#d.pop(inputKey) ->removedValue
#-----------------------------------------------------------------------------------------
print("------------------------------------------------------------")
# File Handling
# ---------------
# Keyboard <STDIN> -<-- input()---- python ----- print()-->- Monitor(STDOUT)
#                                -------------
#                                    | read/write
#                                    |
#                                  storage(FILE)

# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# 2. Read data from <STDIN> -> Python -> Create a newFile
#                                        and write data to FILE
#
# 3. Reading data from <file1> ->python ->create/write data to file2
# --------------------------------------------------------------------
# Add files to a VS Code workspace:
# 1. Open the destination folder with File > Open Folder.
# 2. Drag files from File Explorer into the VS Code Explorer pane, or copy
#    and paste them into the destination folder.
# 3. To upload to a website or server, use that service's upload feature or
#    its VS Code extension; the steps depend on the destination.
#----------------------------------------------------------------------------
# 1. Read data from <FILE> to python -> Display to monitor (STDOUT)
#
# file_object = open(inputFile,mode)
# file_object.read() -> str <or> file_object.readlines() ->list
# file_object.close()
fobj = open('emp.csv','r')
print(fobj.read())
fobj.close()
fobj = open('emp.csv','r')
lines = fobj.readlines()
fobj.close()
print(lines)
#----------------------------------------------------------------------
print("------------------------------------------------------------")
# Function
# ------------
# Code block - set of statements/code/instruction
# Code reusable
# 1. function definition
#  ----------------------
#  def functionName():
#       ......
# def <-- keyword
# ---
# 2. function call - to invoke a definition
# functionName()
fobj = open(r1_path,'r')
s1 = fobj.read()
fobj.close()
print(s1)
print('other operation-1')
fobj = open(r1_path,'r')
s1 = fobj.read()
fobj.close()
print(s1)
print('next operation-2')
print('End of the line')
def f1():
  fobj = open(r1_path,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1()
print('other operation-1')
f1()
print('Next operation-2')
print('End of the line')
fobj = open(r1_path,'r')
s1 = fobj.read()
fobj.close()

fobj = open(r2_path,'r')
s2 = fobj.read()
fobj.close()

fobj = open('emp.csv','r')
s3 = fobj.read()
fobj.close()
def f1(fname):
  fobj = open(fname,'r')
  s = fobj.read()
  fobj.close()
  print(s)

f1(r1_path) # 1st call
print('other operation-1')
f1(r2_path) # 2nd call
f1('emp.csv') # 3rd call
print('Next operation-2')
print('End of the line')

def f1(a1,a2): # Required Arguments
  print("a1=",a1,"a2=",a2)

# f1() TypeError: f1() missing 2 required positional arguments: 'a1' and 'a2'
# f1(100) TypeError: f1() missing 1 required positional argument: 'a2'
# f1(10,20,30) TypeError: f1() takes 2 positional arguments but 3 were given
f1(100,200)
f1('Data1',True)
f1([],[])

def f1(a1=True,a2=100): # default arguments
  print("a1=",a1,"a2=",a2)

f1()
f1(450)
f1(15,25)
#f1(1,2,3) TypeError: f1() takes from 0 to 2 positional arguments but 3 were given
L = []
L.append('data1')
L.append(['D1','D2'])
# L.append() # Error
# L.append("D1","D2") # Error
####
L.pop(1)
L.pop()

# def pop(index = -1):
def f1(a1,a2,a3,a4=True,a5='data'):
  print("OK")

f1(10,20,30)
def f1():
  global app,port
  app = 'fastApi'
  port = 8000

def f2():
  print('From f2 block:')
  print(f'App name {app} port:{port}')

def f3():
  print(f'running port number:{port}')

f1()
f2()
f3()
#-----------------------------------------------------
L = []

def f1(a):
  if(a >50):
    return a+100

for var in [51,52,53,10,20,30]:
  r = f1(var)
  L.append(r)

print(L[-3:])

# Task-1
# ----------
# 1. Create an empty dict
# 2. read a networks.cfg file - read line by line
#     split each line into multiple values based on =
#     initialize splitted values to dict(Key:value)
# 3. display - dict key:value
# 4. update:
#       onboot=true
#       botoproto=static
#    add:
#      IPADDR=10.20.30.40
#      PREFIX=24
#      DOMAIN=example.com
#      DNS1=122.344.55.55
#      DNS2=333.444.23.44
# 5. display - updated dict
# 6. create a new network config file(ex: new_networks.cfg)
# 7. write updated dict data -> new_networks.cfg file
#                                (INI format) onbo

import pprint

networks = {} # empty dict

with open('network.cfg','r') as fobj: # open a network.cfg file
  for var in fobj.readlines(): # read line by line
    var = var.strip() # remove \n
    K,V = var.split('=') # split each line into multiple values
    networks[K] = V # add splitted data to dict

pprint.pprint(networks) # display network

# update
networks['onboot'] = 'true'
networks['bootproto'] = 'static'
# add
networks['IPADDR'] = '10.20.30.40'
networks['PREFIX'] = 24
networks['DOMAIN'] = 'example.com'
networks['DNS1'] = '122.344.55.55'
networks['DNS2'] = '333.444.23.44'

# updated dict
print('') # empty line
pprint.pprint(networks) # display network params

# write updated dict to new_networks.cfg
with open('new_networks.cfg','w') as fobj:
  for K,V in networks.items():
    fobj.write(f'{K}={V}\n')

#--------------------------------------------------------------
print("--------------------------------------------------------")

def f1():
  networks = {}
  return networks

def f2(networks):
  with open('network.cfg','r') as fobj:
    for var in fobj.readlines():
      var = var.strip()
      K,V = var.split('=')
      networks[K] = V
  return networks

def f3(networks):
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value

def f4(networks):
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks

def f5(networks):
  with open('new_networks.cfg','w') as wobj:
    for var in networks:
      wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile


empty_networks = f1()
file_networks = f2(empty_networks)
f3(file_networks)
updated_networks = f4(file_networks)
print('\n Updated dict details:-')
f3(updated_networks) # calling again with different params
f5(updated_networks)

#------------------------------------------------------------------------
print("--------------------------------------------------------")
# File: network_automate.py
# -----------------------------
'''This is network automation script
to convert from dynamic to static configuration'''

def f1():
  ''' this block will create empty dict'''
  networks = {}
  return networks

def f2(networks):
  '''reading config file and return dict'''
  with open('network.cfg','r') as fobj:
    for var in fobj.readlines():
      var = var.strip()
      K,V = var.split('=')
      networks[K] = V
  return networks

def f3(networks):
  '''Display network details'''
  for var in networks:
    print(f'{var} - {networks[var]}') # display key-value

def f4(networks):
  '''network operation'''
  networks['onboot'] = 'true'
  networks['bootproto'] = 'static'
  networks['IPADDR'] = '10.20.30.40'
  networks['PREFIX'] = 24
  networks['DOMAIN'] = 'example.com'
  networks['DNS1'] = '122.344.55.55'
  networks['DNS2'] = '333.444.23.44'
  return networks

def f5(networks):
  '''create a new config and write updated dict'''
  with open('new_networks.cfg','w') as wobj:
    for var in networks:
      wobj.write(f'{var}={networks[var]}\n') # writing updated dict to configFile

# Task-2
#--------
# update ATM - pin example
# create a pin_history.log file - append mode
# to track all user entries - validpin/invalidpin/pinblocked into pin_history.log
# file
# -----

import time
fobj = open('pin_history.log','a')
pin = 1234
count = 0
max = 3
while(count < max):
  p = input('Enter a pin Number:')
  count = count + 1
  if int(p) == pin:
    fobj.write(f'Success pin is matched - {count} pin entry date/time: {time.ctime()}\n')
    print(f'Success pin is matched - {count}')
    break # exit from loop
  else:
    fobj.write(f'Failed user input pin:{p} - pin entry date/time:{time.ctime()}\n')

if(int(p) != pin):
  print('pin is blocked')
  fobj.write(f'pin is blocked at {time.ctime()}\n')

fobj.close()
#--------------------------------------------------------------------------
print("--------------------------------------------------------")
# Functional programming
# ---------------------------
# 1. lambda
# 2. list comprehension
# 3. iterator,generator
# 4. map,filter <== functionalCode

L = []
def f1(a):
  return a+100

for var in [10,20,30,40,50]:
  r = f1(var)
  L.append(r)
print(L)
#-------------------------- procedure style
print(list(map(lambda a:a+100,[10,20,30,40,50]))) # functionalStyle
# lambda
# -----------
# 1. lambda - python keyword
# 2. |->unamed function
# 3. function call with args and return value
#    ------------------------------------------
# 4. lambda <list of args>:basicOperation
#
def f1(a1,a2):
  return a1+a2
f1(10,20) # named function call with args
f2 = lambda a1,a2:a1+a2
f2(10,20) # unnamed functioncall with args
def f3(a1):
  return a1 * 0.18

f3(1500)
f4 = lambda a1:a1 *0.18
f4(1500)
f5 = lambda a:a.upper()
f5('welcome')
def F5(a):
  return a.upper()

F5('welcome')
f6 = lambda a1,a2: a1 >a2
f6(150,45)
f6(45,500)
def fx(a):
  if(a >100 and a<200):
    return a+100
  elif(a >500 and a <600):
    return a+500
  else:
    return a+1000
f7 = lambda a1:fx(a1) # like nested function call
import math
def fy(a):
  return math.sin(a)

fy(30)
FY = lambda a:math.sin(a)
FY(30)
def fz(a):
  return a.split(':')
fz('root:x:bin:bash')
FZ=lambda a:a.split(':')
FZ('root:x:bin:bash')
# 2. list comprehension
# --------------------------
# list append operation

L = []
for var in [10,20,30,40,50]:
  r = var + 100
  L.append(r)
print(L)
# [value for iterable]
#          ---(1)---
# ---(2)--
[var+100 for var in [10,20,30,40,50]]
L = []
for var in [10,20,30,40,50]:
  if(var >30):
    r = var + 100
    L.append(r)
  else:
    r = var + 500
    L.append(r)
print(L)
# [True block if condition else False block for iterable]
#                                            ---(1)---
#             -------(2)----------
