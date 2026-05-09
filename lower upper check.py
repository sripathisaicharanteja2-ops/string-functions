Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> a="hello"
>>> a.isupper()
False
>>> a.islower()
True
>>> a.isdigit()
False
>>> a.isalpha()
True
>>> b="hello world"
>>> b.isalpha()
False
>>> c="helloworld"
>>> c.isalpha()
True
>>> d=890
>>> d.isdigit()
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    d.isdigit()
AttributeError: 'int' object has no attribute 'isdigit'
>>> e="12345"
>>> e.isdigit()
True
>>> x="pooja1234"
>>> x.isalnum()
True
>>> y="pooja@1234"
>>> y.isalnum()
False
