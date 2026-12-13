def f1(a1,a2):
    return int(a1)+int(a2)

def f2(a1):
    return a1.upper()


def testf1():
    assert f1(10,20) == 30

def testf2():
    assert f2('abc') == 'ABC'

#----------------------------------------------------------------------------------
print("------------------------------------------------------------------------")

import pytest
import sys

@pytest.mark.skip
def test_payment():
    assert 100 + 50 == 150

def test_add():
    assert 10 + 20 == 30

def test_sub():
    assert 10 - 5 == 5
    
@pytest.mark.skipif(sys.platform != "linux",reason="This test require Linux")
def test_linux_features():
    assert True
        
@pytest.mark.xfail(reason="known bug")
def test_bug_feature():
    assert 10 - 5 == 10

#----------------------------------------------------------------------------------
print("------------------------------------------------------------------------")

import pytest

@pytest.mark.integration
def test_database_connection():
    assert True

@pytest.mark.integration
def test_api_database_flow():
    assert True
    
@pytest.mark.slow
def test_large_file_processing():
    assert True

def test_fx():
    assert True

#----------------------------------------------------------------------------------
print("------------------------------------------------------------------------")

import pytest

@pytest.fixture
def input_data():
    var = 39
    return var

def test_divisible_by_3(input_data):
    assert input_data % 3 == 0
    
def test_divisible_by_6(input_data):
    assert input_data % 6 == 0

#----------------------------------------------------------------------------------
print("------------------------------------------------------------------------")

import pytest
import requests

@pytest.fixture
def input_data():
    r = requests.get('https://www.python.org')
    return r.status_code

def test_get_url(input_data):
    assert input_data == 200

#-----------------------------------------------------------------------------------
print("------------------------------------------------------------------------")

import sqlite3
if __name__ == "__main__":
  conn = sqlite3.connect('emp.db')
  if not (conn):
    print('DB connection is failed')
    exit()
  sth = conn.cursor()
  sth.execute("create table if not exists emp(eid INT,ename TEXT,edept TEXT,eplace TEXT,ecost INT)")

  with open('emp.csv') as fobj:
    for var in fobj:
      eid,ename,edept,eplace,ecost = var.split(',')
      sth.execute('insert into emp(eid,ename,edept,eplace,ecost) values(?,?,?,?,?)',(eid,ename,edept,eplace,ecost))
      dept = input('Enter a search dept:')
      sth.execute("select *from emp where (?)",(dept,))
      for var in sth:
        print(var)
        eID,eNAME,eDEPT,ePLACE,eCost = var
        with open('r1.log','a') as wobj:
          wobj.write(f'{eNAME}:{eDEPT}:{ePLACE}\n')