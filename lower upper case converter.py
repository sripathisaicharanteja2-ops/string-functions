Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #upper()
>>> a="python"
>>> a.upper()
'PYTHON'
>>> #lower()
>>> b="HELLO"
>>> b.lower()
'hello'
>>> c="python"
>>> c.upper("p")
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    c.upper("p")
TypeError: str.upper() takes no arguments (1 given)
>>> c.capitalize()
'Python'
>>> d="python course"
>>> d.title()
'Python Course'
>>> e="i am in class"
>>> e.title()
'I Am In Class'
>>> d[3].upper()
'H'
>>> print(d)
python course
