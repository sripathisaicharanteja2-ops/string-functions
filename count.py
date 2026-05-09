Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #count()
>>> a="twinkle twinkle little star"
>>> count(a)#it will give error
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    count(a)#it will give error
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count("twinkle")
2
>>> a.count("k")
2
>>> a.count(" ")
3
