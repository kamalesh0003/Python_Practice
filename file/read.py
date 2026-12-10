with open('r1.log', 'r') as r1:
	s = r1.read()  # reading from r1.log

with open('file.log', 'w') as wobj:
	wobj.write(s)  # writing to file.log

fobj = open('InputFile','r')

wobj = open('ResultFile','w')

s = fobj.read() # reading from InputFile
wobj.write(s)   # writing to ResultFile

fobj.close()
wobj.close()
# ContextManager
# -----------------
# with
# as
# ------//python keywords

with open('emp.csv','r') as fobj:
  L = fobj.readlines()
  for var in L:
    print(var.strip())

with open('r2.log','w') as wobj:
    wobj.write('data-1\n')
    wobj.write('data-2\n')
    wobj.write('data-3\n')
    wobj.write('data-4\n')

# findstr/grep command demonstration
# --------------
# 1. open and read input file - line by line
# 2. use membership operator - search a pattern
# 3. display matched pattern lines only

pattern = 'data-2'
with open('r2.log','r') as robj:
    for line in robj:
        if pattern in line:
            print(line.strip())
# --------------------------------------------------------