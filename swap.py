Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a=45
>>> b=60
>>> a=temp
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a=temp
NameError: name 'temp' is not defined
>>> temp=a
>>> a=b
>>> b=temp
>>> print("swap of a,b is ",a,b)
swap of a,b is  60 45
>>> import math
>>> swap(a,b)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    swap(a,b)
NameError: name 'swap' is not defined
>>> a=10
>>> b=20
>>> a=a+b
>>> b=a-b
>>> a=a-b
>>> print(a,b)
20 10
