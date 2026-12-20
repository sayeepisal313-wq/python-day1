Python 3.15.3 (tags/v3.15.3:3c3c05e, Dec  8 2026, 12:38:11) [MSC v.1952 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> print("Hello")
Hello
>>> print("Sayee")
Sayee
>>> x=8;
>>> y=9;
>>> x+y;
17
>>> print(x+y)
17
>>> x-y;
-1
>>> print(x-y)
-1
>>> x*y;
72
>>> print(x*y)
72
>>> x/y;
0.8888888888888888
>>> print(x/y)
0.8888888888888888
>>> x**y;
134217728
>>> x%y
8
>>> x//y
0
>>> &
SyntaxError: invalid syntax
>>> x&y
8
x|y
9
X and Y
Traceback (most recent call last):
  File "<pyshell#18>", line 1, in <module>
    X and Y
NameError: name 'X' is not defined. Did you mean: 'x'?
x AND y
SyntaxError: invalid syntax
x AND y;
SyntaxError: invalid syntax
x AND y
SyntaxError: invalid syntax
x&&y
SyntaxError: invalid syntax
x&&y;
SyntaxError: invalid syntax
print(x>y and b>7)
False
print(x>y and b>8)
False
print(x>y or y>9)
False
pie=3.14;
r;
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    r;
NameError: name 'r' is not defined
r="";
h="";
area=pie*r*r*h;
Traceback (most recent call last):
  File "<pyshell#31>", line 1, in <module>
    area=pie*r*r*h;
TypeError: can't multiply sequence by non-int of type 'float'
r=float(input("Enter radius:"))
Enter radius:5
h=float(input("Enter height:"))
Enter height:10
pi=3.14
tsa=2*pi*r*(r+h)
volume=pi*r*r*h
print("Total Surfaced  Area=",tsa)
Total Surfaced  Area= 471.00000000000006
print("volume=",volume)
volume= 785.0
a= int(input("Enter first number:"))
Enter first number:10
b= int(input("Enter  second number:"))
Enter  second number:20
print("Before swapping:")
Before swapping:
print("a=",a)
a= 10
print("b=",b)
b= 20
a,b=b,a
print("After swapping:")
After swapping:
print("a=",a)
a= 20
print("b=",b)
b= 10
