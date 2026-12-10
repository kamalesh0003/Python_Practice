# List Tuple Dict set and MD
# File Handling

pname = 'Laptop'
pcost = 59999.45
pid = 123
pstatus = True
# -------------- initialization

# List - Collection of different types of value
# -----  [] , index based , slicing , mutable(add/modify/delete)
# ListName = [list of items]

prod_info = ['Laptop',59999.45,123,True]
print(type(prod_info))
print(len(prod_info))
# Accessing list elements
print(prod_info[0])
print(prod_info[1:])
print(prod_info[:3])
print(prod_info[::2])

# Modifying list elements
prod_info[1] = 54999.99
print(prod_info)

# Adding elements to the list
prod_info.append('New Element')
print(prod_info)

# Deleting elements from the list
del prod_info[0]
print(prod_info)

#---------------------------------------------------
for var in 'hello':
  print('TestMessage',var)

print('') # empty line

for var in ['hello']:
  print('DevMessage:',var)

for var in ['hello','world']:
  print('InfoMessage:',var)

for var in ['error','warning']:
  print('ErrorMessage:',var)

for var in ['debug','trace']:
  print('DebugMessage:',var)

print('------------------')
# list is mutable
# To modify an existing item
# listName[OldIndex] = UpdatedValue
L=['D1','D2',140,44.32,True,'D3']
L[1] = 'Demo1' # modification
print(L)

# Task
# Write a python program:
# Create an empty list and display no.of items using len() ->0
# use - while loop - limit is 5
#        - read a deviceName from <STDIN>
#        - append/add input deviceName to an existing list
# display no.of items ->5
# using for loop - display list of devices one by one.
# -----------------------------------------------------------------
devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)

print("------------------------------------------")

devices = [] # empty list
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  dname = input('Enter a device name:')
  if dname in devices:
    print(f'Sorry the device {dname} is already exists')
    continue
  else:
    devices.append(dname) # add input data to an existing list
  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for var in devices:
  print(var)
#--------------------------------------------------------------------------
print("-----------------------------------------------------------")
records = ('101,raj,sales,pune,1000','102,tom,HR,bglore,2000',
           '103,leo,prod,mumbai,3000','104,shan,sales,hyd,4000',
           '105,bibu,prod,chennai,5000')
#  Given tuple
#  |->Iterate a given tuple
#  |->Display Emp name in Title case
#  |->Display Emp working City in Uppercase
#  |->Calculate Sum of emp's cost and display total cost at the end
#
total_cost = 0
for record in records:
    emp_id, emp_name, emp_dept, emp_city, emp_cost = record.split(',')
    print(f'Emp Name: {emp_name.title()}')
    print(f'Emp City: {emp_city.upper()}')
    total_cost += int(emp_cost)
print(f'Total Cost: {total_cost}')

#--------------------------------------------------------------------------
print("-----------------------------------------------------------")

# import <module>
# config_Files = <module>.fx()
config_Files = ('/etc/f1','/etc/f2','/etc/f3','/etc/f4')
#
# delete 1st index
# append new config C:\\win32\\f1.cfg
# modify 0th index /etc/hosts
# convert tuple to list to perform modifications
config_Files = list(config_Files)
# delete 1st index
del config_Files[1]
# append new config C:\\win32\\f1.cfg
config_Files.append('C:\\win32\\f1.cfg')
# modify 0th index /etc/hosts
config_Files[0] = '/etc/hosts'
print(config_Files)
#---------------------------------------------------------------------------------
# List of List  -> [ [],[],[],...]
# List of Tuple
# Tuple of List
# Tuple of Tuple
# ----------------// MD
# list []
# tuple ()
infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']
## Vs
infra = [ infra1,infra2,infra3] # List of List
print(infra)
print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])
infra1 = ['Linux','bash','root','16Gb-RAM','i5']
infra2 = ['OL5','KSH','userA','8Gb-RAM','i3']
infra3 = ['OL6','TCSH','userB','8Gb-RAM','i7']

infra = [ infra1,infra2,infra3] # List of List
print(infra)
# increase OL5 server 16Gb-RAM
# add 550GB SSD to OL6 server
# add new DEB15 Linux server details to an existing infra servers
# ex: ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
# -----------------------------------------------------------
# using infra variable
for server in infra:
    if server[0] == 'OL5':
        server[3] = '16Gb-RAM'
    if server[0] == 'OL6':
        server.append('550GB SSD')

deb15 = ['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD']
infra.append(deb15)

print(infra)
infra[1][3] = '16Gb-RAM' # infra[1][-2] = '16Gb-RAM'
infra[2].append('550GB SSD')
infra.append(['DEB15','/bin/bash','admin','16Gb-RAM','i7','systemD'])
print(infra)
print(len(infra))
T = ([],[])    # tuple of list
print("A:",len(T)) # 2
T[0].append('D1')
T[0].append('D2')
T[0].append('D3')
T[0].append('D4')
T[0].append('D5')
print("B:",len(T)) # 2
# -------------------------------------------------------
# List of tuple
#------------------
# [(),(),()]

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = [infra1,infra2,infra3]
print(infra)
print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])
#--------------------------------------------------------------
## List of tuple
# [(),(),()]

infra1 = ('Linux','bash','root','16Gb-RAM','i5')
infra2 = ('OL5','KSH','userA','8Gb-RAM','i3')
infra3 = ('OL6','TCSH','userB','8Gb-RAM','i7')

infra = [infra1,infra2,infra3]
print(infra)
print(infra[0])
print(infra[0][0])
print(infra[0][1])
print(infra[0][2])
print(infra[0][-1])
#-------------------------------------------------------------------
# dict - Collection of items - key:value // data
# ----
#  |-> NOT index based
#  |-> mutable
#  |-> dict key must be unique ; value can duplicate
#  |-> {}
#  |-> dictName = {'Key1':Value,'Key2':Value,'Key3':Value}
#                   -----------|------------|------------
#
#   |  Key   |  Value |
#   +-----------------+
#   |        |        |
#   +--------|--------+
#   |        |        |
#   +-----------------+
#   |        |        |
#   +-----------------+
emp = {'eid':123,'ename':'Raj','edept':'sales'}
print(type(emp))
print(len(emp))
print(emp['eid'])
print(emp['ename'])
print(emp['edept'])
print(emp.get('eid'))
print(emp.get('ename'))
print(emp.get('edept'))
print(emp.keys())
print(emp.values())
print(emp.items())
print('eid' in emp)
print('ename' in emp)
print('edept' in emp)
print('eage' in emp) # False, key does not exist
print('eid' not in emp) # False, key exists
print('eage' not in emp) # True, key does not exist
for var in emp:
  print(var) # list of keys
  print(emp[var]) # list of values corresponding to keys
# emp['eid']
# dictName['Key'] ->Value
for key in emp:
  print(emp[key]) # value
for key in emp:
  print(f'{key} - {emp[key]}')
#-----------------------------------------------------------------
# in html
# Enter a login: <input type="text" name="n1"> ...
# |              _____________
# Enter a login :|____leo_______|
#         ..
#  (Sumit)
#    |---------------------------> {'n1':'leo'}
#                                  ==============
# How to modifi an existing dict data
# dictName[oldKey] = UpdateValue
#
d={'K1':100,'K2':1.44,'K3':'demoA','K4':True}
print(d)
d['K2'] = "/etc/networks" # modification
print(d)
# dictName[oldKey] = UpdateValue  - modification
# Vs
# dictName[newKey] = Value        - adding new data
d['K5'] = 'newValue' # adding new data
print(d)
#-----------------------------------------------------------------
# Removing data from dict
# dictName.pop('Key') -> removes the key-value pair
d.pop('K3')
print(d)
# dictName.pop('Key') -> removes the key-value pair
# dictName.popitem() -> removes the last inserted key-value pair
d.popitem()
print(d)
# dictName.clear() -> removes all key-value pairs
d.clear()
print(d)
d['K2'] = '/var/log/r1.log' # modification
d['K5'] = '10.20.30.40'     # adding new data
print(d)
#-----------------------------------------------------------------
print("------------------------------------------------------------")

devices = {} # empty dict
print(f'No.of devices:{len(devices)}')

c = 0
while(c < 5):
  K = input('Enter a device ID:')
  dname = input('Enter a device name:')
  if K in devices:
    print(f'Sorry the device {K} is already exists')
    continue
  else:
    devices[K] = dname # adding new data to an existing dict

  c = c + 1
print(f'\nNo.of devices:{len(devices)}')
print('List of devices:-')
for key in devices:
  print(f'{key} - {devices[key]}')

print("------------------------------------------------------------")
#------------------------------------------------------------------------

e1 = {'eid':[101,102,103],
      'ename':['Mr.A','Mr.B','Mr.C'],
      'edept':('sales','prod','devops'),
      'eplace':{'p1':'pune','p2':'bglore','p3':'hyderabad'}}
print(type(e1))
print(e1['eid'][0])
print(e1['ename'][0])
print(e1['edept'][0])
print(e1['eplace']['p3'])
#--------- =========
#    [key][nestedValue]
#
devices = [{'id':'R1','name':'routerA','config':'/etc/f1'},
           {'id':'R2','name':'routerB','config':'/etc/f2'},
           {'id':'R3','name':'routerC','config':'/etc/f3'}]

# Q1. determine the devices type
# Q2. display /etc/f2 file
# Q3. modify  /etc/f3 -> /etc/lib/f3.cfg
# Q4. add new key called device_status - initialize bool value
print(type(devices)) # Q1
print(devices[1]['config']) # Q2
devices[2]['config'] = '/etc/lib/f3.cfg' # Q3
for device in devices:
  device['device_status'] = False # Q4
print(devices)

guest= [{'host':'rhl5'},{'host':'rhl6'},{'host':'rhl7'}]
print(type(guest))
print(guest[0]['host'])
print(guest[1]['host'])
print(guest[2]['host'])
guest={'host':['rhl5','rhl6','rhl7']}
print(guest['host'][0])
print(guest['host'][1])
print(guest['host'][2])
#-----------------------------------------------------------------------
print("------------------------------------------------------------")
# [Instance-Host]
#  - OS name
#  - vm.cfg
#  - IPAddress
#  - portNumber

# list of dict

# dict of list

# Example of list of dict
instances = [{'host':'rhl5','os':'linux','vm_cfg':'/etc/vm1.cfg','ip':'10.0.0.1','port':22},
             {'host':'rhl6','os':'linux','vm_cfg':'/etc/vm2.cfg','ip':'10.0.0.2','port':22},
             {'host':'rhl7','os':'linux','vm_cfg':'/etc/vm3.cfg','ip':'10.0.0.3','port':22}]
print(instances)    
# calling inside the list of dict
print(instances[0]['host'])
print(instances[1]['host'])
print(instances[2]['host'])
# Example of dict of list
instances_dict = {'host':['rhl5','rhl6','rhl7'],
                  'os':['linux','linux','linux'],
                  'vm_cfg':['/etc/vm1.cfg','/etc/vm2.cfg','/etc/vm3.cfg'],
                  'ip':['10.0.0.1','10.0.0.2','10.0.0.3'],
                  'port':[22,22,22]}
print(instances_dict)
#calling inside the dict of list
print(instances_dict['host'][0])
print(instances_dict['host'][1])
print(instances_dict['host'][2])

# Java Script Object Notation - JSON
# -----------------------------------
# Client --------request--->--------- Server --->----- serverscripts
#                                                       |
#  ---------------------<-------------------------------|
#            response  1. Webpage <html>+{{data}}..</html>
#            response  2. Data Only - JSON
#
# python  ------------------- json
# int,float                   int,float
#  str                        str
# True False                   true false
# None                          nil
# list  <----------------------> array
# tuple ------------------------> array (mutable)
# dict <-------------------------> object {'key':Value}

import json

# from json to python
# json.loads(input_json) ->convert_to python

# from python -> json
# json.dumps(input_python) ->output_to json

d={'K1':('D1','D2','D3'),'K2':[10,20,30],'K3':{'K1':'V1','K2':'V2'}}
print(type(d))
js = json.dumps(d) # convert to json
print(type(js))
print(js)

# from json to python
py = json.loads(js)
print(type(py))
print(py)
json.dumps(d,indent=2) # convert to json
print(json.dumps(d,indent=2))
#-----------------------------------------------------------------------------
print("------------------------------------------------------------")
# set  - Collection of unordered items
# ----
#   |-> is not index based
#   |-> is not key:value pair
#   |-> not allows duplicate item

print(type({}))

s = {'K1','K2',10,20,10,10,10,20,10,10,'K1','V1','K2'}
print(type(s),len(s))
print(s)
L = ['data1','data2','data2','data2','data3','data3']
print(len(L))
print(set(L))  # convert list to set to remove duplicates
print(len(set(L)))  # length of unique items in the list
s={'D1','D2'}
s.add('D3') # setname.add(Single)
s.update(['D4','D5','D3']) # setname.update(collection)
print(s)
s={'D1',10,20,30,40,50}
s.remove(10) # 1
s.discard(30) # 2
s.pop()
print(s)
log1 = ['systemd','init','apache2','httpd']
log2 = ['init','apache2','prometheus','winutils']

set(log1) # typecast to set
set(log2) # typecast to set

# union
# intersection
# difference
# symmetric_difference
print(set(log1).union(set(log2)))  # union
print(set(log1).intersection(set(log2)))  # intersection
print(set(log1).difference(set(log2)))  # difference
print(set(log1).symmetric_difference(set(log2)))  # symmetric_difference

#-----------------------------------------------------------------------------
print("------------------------------------------------------------")

## module
#  ----------
#  |->existing python code/file
#  |->Code resuable
# ex: json requests pprint ...

'''
E:\> dir {Enter}
<empty> - There is no file
E:\> notepad ab.py # create a new python

file: E:\ab.py
-------------------
app = 'flask'
port = 5000
-------------------
E:\> dir {Enter}
ab.py
E:\> python ab.py {Enter}
<empty>

E:\>python {Enter}
>>>
>>> import ab   # sourcing / including/loading
>>> ab.app      # <moduleName>.<member>
flask
>>> exit()
E:\>notepad p1.py
import ab
print(ab.app)
------------------
E:\>python p1.py
flask
E:\> dir
ab.py <== loadable file
p1.py <== running file

ab.py
p1.py
----------//same directory
E:\>mkdir Demo
E:\>cd Demo
E:\Demo\>notepad p2.py
import ab
print(ab.app)

E:\Demo\> python p2.py
ModuleNotFound 'ab' module
..............

import module
|-> 1st test - where module is located ? refer sys.path ->list
E:\>                                           ---------
     |->2nd -> if module is exists
                                |-> pvm ab.py -> ab.pyc
                                     |-> ab.pyc
                                     __pycache__/ab.pyc
pip install <moduleName>
mac/linux -> pip3 install <moduleName>

'''
import os
import sys
sys.platform
print(sys.platform)
print(sys.path)
print(os.getcwd())  # current working directory