# -----------------------------------------
# 1. VARIABLES, NUMBERS, STRINGS
# -----------------------------------------
print("\n--- VARIABLES ---")
counter = 100.00
miles = 100
name = "Mehvish"
print(counter, miles, name)

print("\n--- NUMBERS ---")
print(2)
print(2 + 3)
print(2.3 + 5.5)
print(2 ** 2)

print("\n--- STRINGS ---")
stringVariable = 'Hello World'
print(stringVariable[0])
print(stringVariable[1:5])

stringVariable = stringVariable[:6] + "Python"
print("Updated:", stringVariable)

variable = "Hello"
print(variable * 3)
print(variable + "Python")

# -----------------------------------------
# 2. LISTS
# -----------------------------------------
print("\n--- LISTS ---")
list1 = ['physics', 'chemistry', 1997, 2000]
print(list1)
print(list1[0])
print(list1[1:3])

list1[1] = "computer science"
list1.append("Computer Science")
print(list1)

del list1[2]
print(list1)

list1.remove("computer science")
print(list1)

# -----------------------------------------
# 3. DICTIONARIES
# -----------------------------------------
print("\n--- DICTIONARIES ---")
dict1 = {'Name': "Mehvish", 'Depart': "BCS", 'Batch': 2014}
print(dict1)
print(dict1['Name'])

dict1['Batch'] = "SP14"
dict1['University'] = "COMSATS"
print(dict1)

del dict1['Depart']
print(dict1)

dict1.clear()
print(dict1)

# -----------------------------------------
# 4. TUPLES
# -----------------------------------------
print("\n--- TUPLES ---")
tup = ('Math', '98', 'C programming', '99')
print(tup)
print(tup[1])
print(tup[1:3])

t1 = (12, 34.56)
t2 = ('abc', 'xyz')
t3 = t1 + t2
print(t3)

# -----------------------------------------
# 5. SETS
# -----------------------------------------
print("\n--- SETS ---")
list1 = [1, 2, 3, 4, 5]
my_set = set(list1)
print(my_set)

my_set.add("A")
my_set.update([6, 7])
print(my_set)

# discard does NOT raise error
my_set.discard("X")

# remove WILL raise error
try:
    my_set.remove("X")
except:
    print("Error: X not found")

# -----------------------------------------
# 6. OPERATORS
# -----------------------------------------
print("\n--- OPERATORS ---")
print(1 < 3)
print(15 <= 23)
print('Mehvish' == 'Zeenat')
print("Mehvish" != "Mehvish")

# -----------------------------------------
# 7. IF ELSE
# -----------------------------------------
print("\n--- IF ELSE ---")
if 25 % 2:
    print("Even")
else:
    print("Odd")

# -----------------------------------------
# 8. LOOPS
# -----------------------------------------
print("\n--- FOR LOOP ---")
fact = 1
N = 5
for i in range(1, N + 1):
    fact *= i
print("Factorial:", fact)

print("\n--- WHILE LOOP ---")
a = 0
while a < 5:
    a += 1
    print(a)

# -----------------------------------------
# 9. FUNCTIONS + LAMBDA + MAP + FILTER
# -----------------------------------------
print("\n--- FUNCTIONS ---")
def printme(s):
    print(s)

printme("Hello function!")

def square(x):
    return x * x

print(square(8))

print("\n--- LAMBDA ---")
times3 = lambda var: var * 3
print(times3(10))

print("\n--- MAP ---")
sentence = "It is raining cats and dogs"
words = sentence.split()
lengths = list(map(lambda word: len(word), words))
print(words)
print(lengths)

print("\n--- FILTER ---")
fib = [0,1,1,2,3,5,8,13,21,34,55]
odd = list(filter(lambda x: x % 2, fib))
even = list(filter(lambda x: x % 2 == 0, fib))
print("Odd:", odd)
print("Even:", even)

# -----------------------------------------
# 10. FILE I/O
# -----------------------------------------
print("\n--- FILE I/O ---")
from six.moves import input

# write file
f = open("file.txt", "w+")
f.write("Name: Mehvish Ashiq\nDepartment: BSCS\n")
f.close()

# read file
f = open("file.txt", "r")
print(f.read())
f.close()

# file positions
f = open("file.txt", "r")
print("Read:", f.read(10))
print("Position:", f.tell())
f.seek(0)
print("Again:", f.read(10))
f.close()

import os
os.rename("file.txt", "newfile.txt")
os.remove("newfile.txt")

# -----------------------------------------
# 11. PANDAS SERIES + DATAFRAME
# -----------------------------------------
print("\n--- PANDAS ---")
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Series
s = pd.Series(np.random.randn(5), index=['a','b','c','d','e'])
print(s)
print("Index:", s.index)
print("Without index:\n", pd.Series(np.random.randn(5)))

# dict → series
d = {'a':0., 'b':1., 'c':2.}
print(pd.Series(d))
print(pd.Series(d, index=['b', 'c', 'd', 'a']))

# from scalar
print(pd.Series(5, index=['a','b','c','d','e']))

# ndarray like
print(s[0])
print(s[:3])

print(s[s > s.median()])
print(s[[4, 3, 1]])
print(np.exp(s))
print(s['a'])

s['e'] = 12
print(s)

print("'e' in s:", 'e' in s)
print("Missing label:", s.get('f'))

# vector operations
print(s + s)
print(s * 2)

# rename
s2 = s.rename("new_name")
print(s2)

# -----------------------------------------
# DATAFRAME
# -----------------------------------------
print("\n--- DATAFRAME ---")

d = {
    'one': pd.Series([1, 2, 3], index=['a','b','c']),
    'two': pd.Series([1, 2, 3, 4], index=['a','b','c','d'])
}
df = pd.DataFrame(d)
print(df)

df['three'] = df['one'] * df['two']
df['flag'] = df['one'] > 2
df['foo'] = 'bar'
df['one_trunc'] = df['one'][:2]
print(df)

df.insert(1, 'bar2', df['one'])
print(df)

df2 = pd.DataFrame(np.random.randn(7, 3), columns=['A','B','C'])
print(df + df2)

df3 = df * 5 + 2
print(df3)

print(df3.T)

# -----------------------------------------
# END OF COMBINED CODE
# -----------------------------------------
print("\n--- ALL CODE EXECUTED SUCCESSFULLY ---")
