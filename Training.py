# -*- coding: utf-8 -*-
"""
Created on Fri Jan 27 00:09:56 2023

@author: boyem
"""
from operator import itemgetter
from math import *

"""
With a given integral number n, write a program to generate a dictionary that contains (i, i*i) such that is an integral number between 1 and n (both included). and then the program should print the dictionary.
Suppose the following input is supplied to the program:
8
Then, the output should be:
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}"""

n=int(input())
d=dict()
for i in range(1,n+1):
    d[i]=i*i
print(d)

"""
With a given integral number n, write a program to generate a dictionary that contains (i, i*i) such that is an integral number between 1 and n (both included). and then the program should print the dictionary.
Suppose the following input is supplied to the program:
8
Then, the output should be:
{1: 1, 2: 4, 3: 9, 4: 16, 5: 25, 6: 36, 7: 49, 8: 64}"""

n=int(input())
d=dict()
for i in range(1,n+1):
    d[i]=i*i

print(d)

"""
Define a class which has at least two methods:
getString: to get a string from console input
printString: to print the string in upper case.
Also please include simple test function to test the class methods."""

class Test:
    def __init__(self):
        self.string=""
        
    def getString(self):
        self.string=input()
        
    def printString(self):
        print(self.string.upper())

instance_test=Test()
instance_test.getString()
instance_test.printString()

"""
Write a program that calculates and prints the value according to the given formula:
Q = Square root of [(2 * C * D)/H]
Following are the fixed values of C and H:
C is 50. H is 30.
D is the variable whose values should be input to your program in a comma-separated sequence.
Example
Let us assume the following comma separated input sequence is given to the program:
100,150,180
The output of the program should be:
18,22,24"""

c=50
h=30
d=[x for x in input("Write your numbers separated by comma sequence:  ").split(',')]
for el in d:
    q=round(sqrt((2*c*int(el))//h))
    print(q,end=",")
    
"""
Write a program which takes 2 digits, X,Y as input and generates a 2-dimensional array. The element value in the i-th row and j-th column of the array should be i*j.
Note: i=0,1.., X-1; j=0,1,¡­Y-1.
Example
Suppose the following inputs are given to the program:
3,5
Then, the output of the program should be:
[[0, 0, 0, 0, 0], [0, 1, 2, 3, 4], [0, 2, 4, 6, 8]] """


digits=[x for x in input("Write your two digits separated by comma sequence:  ").split(',')]
x,y=int(digits[0]),int(digits[1])

two_dim=[ [0]*y for _ in range(x)  ]
for x_el in range(x):
    for y_el in range(y):
        two_dim[x_el][y_el]=x_el*y_el
        
print(two_dim)

"""
Write a program that accepts a comma separated sequence of words as input and prints the words in a comma-separated sequence after sorting them alphabetically.
Suppose the following input is supplied to the program:
without,hello,bag,world
Then, the output should be:
bag,hello,without,world"""

items=[x for x in input().split(',')]
items.sort()
print(",".join(items))


"""
Write a program that accepts sequence of lines as input and prints the lines after making all characters in the sentence capitalized.
Suppose the following input is supplied to the program:
Hello world
Practice makes perfect
Then, the output should be:
HELLO WORLD
PRACTICE MAKES PERFECT"""

lines = []
while True:
    words = input()
    if words:
        lines.append(words.upper())
    else:
        break;

for sentence in lines:
    print(sentence)

    
"""
Write a program that accepts a sequence of whitespace separated words as input and prints the words after removing all duplicate words and sorting them alphanumerically.
Suppose the following input is supplied to the program:
hello world and practice makes perfect and hello world again
Then, the output should be:
again and hello makes perfect practice world"""

words=[ w for w in (input("Write here: ").split(" "))]
print(words)
uniq_words=set(words)
print(sorted(uniq_words))


"""
Write a program, which will find all such numbers between 1000 and 3000 (both included) such that each digit of the number is an even number.
The numbers obtained should be printed in a comma-separated sequence on a single line."""

table=[]
for i in range(1000,3001):
    flag=True
    for el in str(i):
        if int(el)%2!=0:
            flag=False
            break
    if flag:
        table.append(int(i))
print(table)

""" Write a program that accepts a sentence and calculate the number of letters and digits.
Suppose the following input is supplied to the program:
hello world! 123
Then, the output should be:
LETTERS 10
DIGITS 3 """

sentence=input("Write down your sentence \n")
dictio={
        "letters":0,
        "digits":0
        }
for letter in sentence:
    if letter.isdigit():
        dictio["digits"]+=1
    elif letter.isalpha():
        dictio["letters"]+=1
        
print(dictio)

"""Write a program that accepts a sentence and calculate the number of upper case letters and lower case letters.
Suppose the following input is supplied to the program:
Hello world!
Then, the output should be:"""

s = input()
d={"UPPER CASE":0, "LOWER CASE":0}
for c in s:
    if c.isupper():
        d["UPPER CASE"]+=1
    elif c.islower():
        d["LOWER CASE"]+=1
    else:
        pass
print("UPPER CASE", d["UPPER CASE"])
print("LOWER CASE", d["LOWER CASE"])

"""Write a program that computes the value of a+aa+aaa+aaaa with a given digit as the value of a.
Suppose the following input is supplied to the program:
9
Then, the output should be:
11106"""

digit=input("Write a digit here: ")

num=digit
number=int(num)
for _ in range(3):
    num=num+digit
    number=number+int(num)
print(number)


""" Use a list comprehension to square each odd number in a list. The list is input by a sequence of comma-separated numbers.
Suppose the following input is supplied to the program:
1,2,3,4,5,6,7,8,9
Then, the output should be:
1,3,5,7,9"""

list=[ num for num in (input("Write: ").split(",")) if int(num)%2!=0     ] 
print(",".join(list))
    
"""
Write a program that computes the net amount of a bank account based a transaction log from console input. The transaction log format is shown as following:
D 100
W 200

D means deposit while W means withdrawal.
Suppose the following input is supplied to the program:
D 300
D 300
W 200
D 100
Then, the output should be:
500"""

list=[]

while True:
    data=input()
    if data:
        list.append(data)
    else:
        break
dic={
     "D":0,
     "W":0
     }
for i,el in enumerate(list):
    if el.startswith("D"):
        liste=list[i].split(" ")
        dic["D"]+=int(liste[1])
    elif el.startswith("W"):
        liste=list[i].split(" ")
        dic["W"]+=int(liste[1])

print(dic)
benefits=dic["D"]-dic["W"]
print(dic,"Benefits =",benefits) 

"""A website requires the users to input username and password to register. Write a program to check the validity of password input by users.
Following are the criteria for checking the password:
1. At least 1 letter between [a-z]
2. At least 1 number between [0-9]
1. At least 1 letter between [A-Z]
3. At least 1 character from [$#@]
4. Minimum length of transaction password: 6
5. Maximum length of transaction password: 12
Your program should accept a sequence of comma separated passwords and will check them according to the above criteria. Passwords that match the criteria are to be printed, each separated by a comma.
Example
If the following passwords are given as input to the program:
ABd1234@1,a F1#,2w3E*,2We3345
Then, the output of the program should be:
ABd1234@1"""
    
passwords=[ el for el in (input("Write your password separated by a comma: ").split(","))    ]
good_passwords=[]
print(passwords)
for el in passwords:
    if len(el)>=6 and len(el)<=12:
        for c in el:
            if c.isalpha():
                letter_checked=True
            if c.isdigit():
                digit_checked=True   
            if c.isupper():
                upper_checked=True  
            if c=="$" or c=="#" or c=="@":
                special_checked=True
                
    if letter_checked==True and  digit_checked==True and  upper_checked==True and special_checked==True:
        good_passwords.append(el)
    letter_checked=False
    digit_checked=False
    upper_checked=False
    special_checked=False
        
print(good_passwords)


"""You are required to write a program to sort the (name, age, height) tuples by ascending order where name is string, age and height are numbers. The tuples are input by console. The sort criteria is:
1: Sort based on name;
2: Then sort based on age;
3: Then sort by score.
The priority is that name > age > score.
If the following tuples are given as input to the program:
Tom,19,80
John,20,90
Jony,17,91
Jony,17,93
Json,21,85
Then, the output of the program should be:
[('John', '20', '90'), ('Jony', '17', '91'), ('Jony', '17', '93'), ('Json', '21', '85'), ('Tom', '19', '80')]"""

list=[]
while True:
    data=input()
    if not data:
        break
    else:
        tup=data.split(",")
        list.append((tup[0],int(tup[1]),int(tup[2])))
        
print(sorted(list,key=itemgetter(0,1,2)))

"""Define a generator which can iterate the numbers, which are divisible by 7, between a given range 0 and n."""
 
n=int(input("Write a number: "))
def my_first_generator(n):
    for i in range(0,n):
        if i%7==0:
           yield i
 
gen=my_first_generator(n)
print(next(gen))


"""Write a program to compute the frequency of the words from the input. The output should output after sorting the key alphanumerically. 
Suppose the following input is supplied to the program:
New to Python or choosing between Python 2 and Python 3? Read Python 2 or Python 3.
Then, the output should be:
2:2
3.:1
3?:1
New:1
Python:5
Read:1
and:1
between:1
choosing:1
or:2
to:1"""

sentence=[ word for word in (input("Write a  sentence: ").split(" "))]
dico={   
      }
for w in sentence:
    dico[w]=sentence.count(w)
    
print(dico)

""" Python has many built-in functions, and if you do not know how to use it, you can read document online or find some books. But Python has a built-in document function for every built-in functions.
    Please write a program to print some Python built-in functions documents, such as abs(), int(), raw_input()
    And add document for your own function"""
    
print(abs.__doc__)
print(int.__doc__)
print(input.__doc__)

def square(num):
    '''Return the square value of the input number.
    
    The input number must be integer.
    '''
    return num ** 2

print(square(2))
print(square.__doc__)

"""Write a program which can filter even numbers in a list by using 
filter function. The list is: [1,2,3,4,5,6,7,8,9,10]."""

liste=[1,2,3,4,5,6,7,8,9,10]
list_filtered=list(filter(lambda v: v%2==0, liste))
print(list_filtered)

"""Write a program which can map() to make a list whose elements are 
square of elements in [1,2,3,4,5,6,7,8,9,10]."""

liste=[1,2,3,4,5,6,7,8,9,10]
list_mapped=list(map(lambda v:v**2, liste))
print(list_mapped)

"""Write a program which can map() and filter() to make a list whose 
elements are square of even number in [1,2,3,4,5,6,7,8,9,10]."""

liste=[1,2,3,4,5,6,7,8,9,10]
final_list=list(map(lambda v:v**2, list(filter(lambda v: v%2==0, liste))))
print(final_list)

"""Define a class named American which has a static method called printNationality."""

class America:
    def __init__(self, nationality):
        self.nationality=nationality
        
    def printNationality(self):
        print(self.nationality)
        
new_yorker=America("newyorker")
new_yorker.printNationality()

"""Define a class named Shape and its subclass Square. The Square class 
has an init function which takes a length as argument. Both classes have 
a area function which can print the area of the shape where Shape's area 
is 0 by default. """

class Shape:
    def printarea(self,para):
        if para==None:
            print("0")
        else:
            print(para*para)

class Square(Shape):
    def __init__(self):
        super().__init__()
    
carre=Square()
carre.printarea(None)
        








