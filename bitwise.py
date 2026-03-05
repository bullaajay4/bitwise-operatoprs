Python 3.14.1 (tags/v3.14.1:57e0d17, Dec  2 2025, 14:05:07) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Comparision
a=8
b=12
a<b
True
a>b
False
b>a
True
b<a
False
a==b
False
a<=b
True
a>=b
False
a!=b
True
#logical
a=5
b=10
a<b and b>a
True
a<=b and b>=a
True
a!=b and a==b
False
a<b or b>a
True
a<=b or b>=a
True
a!=b or a==b
True
not true
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    not true
NameError: name 'true' is not defined. Did you mean: 'True'?
not True
False
not False
True
#identify
a=5
\
a=5
if type(a) is int:
    print("it is int")

    
it is int
if type(a) is float:
    print("it is int")

    
if type(a) is not float:
    print("it is int")

    
it is int
#membership operators
a=2,3,4,5,7,8
if 8 in a:
    print(8)

    
8
if 10 in a:
    print(10)

    

if 10 not in a:
    print(10)

    
10
if 7 in a:
    print(7)

    
7
if 8 in a:
    print(a)

    
(2, 3, 4, 5, 7, 8)
if 10 not in a:
    print(a)

...     
(2, 3, 4, 5, 7, 8)
>>> #bitewise
>>> a=2
>>> b=5
>>> a&b
0
>>> bin(2)
'0b10'
>>> bin(5)
'0b101'
>>> a=3
>>> b=4
>>> a&b
0
>>> a=3
>>> b=7
>>> a&b
3
>>> a=7
>>> b=3
>>> a|b
7
>>> a=7
>>> b=9
>>> a^b
14
>>> a~b
SyntaxError: invalid syntax
>>> a=4
>>> b=5
>>> a~b
SyntaxError: invalid syntax
>>> a=5
>>> b=1
>>> a~b
SyntaxError: invalid syntax
>>> ~a
-6
