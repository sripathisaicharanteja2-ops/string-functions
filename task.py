Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
a=6
b=7
print("multiplication of 6,7"a*b)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
print("multiplication of 6,7",a*b)
multiplication of 6,7 42
print(f"multiplication of {a} * {b} {a*b}")
multiplication of 6 * 7 42
print("multiplication of {a} * {b} ={a*b}".format(a,b))
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    print("multiplication of {a} * {b} ={a*b}".format(a,b))
KeyError: 'a'
print("multiplication of {a} * {b} ={a*b}".format(a,b)")
      
SyntaxError: unterminated string literal (detected at line 1)
print("multiplication of {a} * {b} ={a*b}",.format(a,b)")
      
SyntaxError: unterminated string literal (detected at line 1)
print("multiplication of {} * {} ={}".format(a,b,a*b)")
      
SyntaxError: unterminated string literal (detected at line 1)
print("multiplication of {} * {} ={}".format(a,b,a*b))
      
multiplication of 6 * 7 =42
print(f"multiplication of {a} * {b}= {a*b}")
      
multiplication of 6 * 7= 42
print("multiplication of {} * {} ={}".format(a,b,a*b))
      
multiplication of 6 * 7 =42
a=6
      
b-9
      
-2
a=9
      
b=7
      
c=a*b
      
print("product is=",c)
      
product is= 63
print("the product is {}".format(c))
      
the product is 63
>>> print(f"the product is {c}")
...       
the product is 63
>>> #swapping of 2 varibles
...       
>>> a=45
...       
>>> b=30
...       
>>> a,b=b,a
...       
>>> print("swap of 45,30 is",a,b)
...       
swap of 45,30 is 30 45
>>> print("swap of {}{} is {} {}".format(a,b,b,a))
...       
swap of 3045 is 45 30
>>> KeyboardInterrupt
>>> print("swap of {} {} is {} {}".format(a,b,b,a))
...       
swap of 30 45 is 45 30
>>> print(f"swap of {a} {b} is {b} {a}")
...       
swap of 30 45 is 45 30
>>> a=45
...       
>>> b=30
...       
>>> a=c
...       
>>> c=a
...       
>>> b=c
...       
>>> a=b
...       
>>> print(a,b)
...       
63 63
>>> A=45
...       
>>> B=87
...       
>>> temp=A
...       
>>> B=temp
...       
>>> A=B
...       
>>> print(A,B)
...       
45 45
