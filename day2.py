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