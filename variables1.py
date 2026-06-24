Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#variables
a=8;b=4
print(a+b)
12
a,b=3,5
print(a+b)
8
a,b,2,4,5
(3, 5, 2, 4, 5)
a,b=3,4
print(a,b)
3 4
a,b,c=2,4,5,7,8
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    a,b,c=2,4,5,7,8
ValueError: too many values to unpack (expected 3, got 5)
a=b=c=10
print(a=b=c)
SyntaxError: invalid syntax
print(a,b,c)
10 10 10
>>> #unpacked
>>> a,b,c=(3,5,6)
>>> print(a,b,c)
3 5 6
>>> #doesn't give spaces instead we use underscore
>>> first name="Vardhini"
SyntaxError: invalid syntax
>>> first_name="Vardhini"
>>> print(first_name)
Vardhini
>>> fname="Vardhini"
>>> lname="p"
>>> print(fname+lname)
Vardhinip
>>> print(fname+" "+lname)
Vardhini p
>>> print(fname,lname)
Vardhini p
>>> #case sensitive
>>> name="vardhini"
>>> print(name)
vardhini
>>> NAME="vardhini"
>>> print(NAME)
vardhini
>>> Name="Vardhini"
>>> print(Name)
Vardhini
>>> #delete
>>> a=3
>>> print(a)
3
>>> del a
>>> print(a)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    print(a)
NameError: name 'a' is not defined
