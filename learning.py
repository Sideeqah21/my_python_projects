"""
print("hello") #prints hello

name = input("Enter your name  : ") #takes user request
print("hello", name) #acknowledges user

print(type(name)) #checks data type

noun = "Maryam" #stores a string
age = 15 #stores an integer
height = 11.9 #stores a float number
is_student = True #stores a boolean(True)
print(type(noun))
print(type(age))
print(type(height))
print(type(is_student))

x, y, z = 2, 4, 6 #assigning multiple variables in one line
print(x) 
print(y)
print(z)
a = b = c = 4 #assigning same values to multiple variables
print(b)
print(a, b, c)

height = "13" #stores the value as a string
height = int(height) #changes the type of data type to integer
print(type(height)) #prints height as an integer

age = 13 #stores the value as an integer
age = str(age) #changes the type of data type to string
print(type(age)) #prints age as a string

x, y = 16, 8
print(x/y) #divides and leaves answers with decimals(float)
print(x//y) #divides and doesn't add decimals
x += 2 #adds 2 to the value of x
print(x) 

#unpacking a collection
fruits = ["apple","banana","grape","cucumber","maize"]
a, b, c, d, e = fruits #assign each letter to an element 
print(a)  
print(b)
print(c)
print(d)
print(e)
a, *rest = fruits # * is used to collect extra values into a list
print(b)

name = "Maryam" #stores a string
age = 15 #stores an integer
#prints the word in "", and the stored value in between a comma
print("My name is" ,name, "and I am" ,age, "years old")
age = int(input("How old are you?  ")) #ask for user's age in integer
print("Next year, you will be" ,age+1, "years old") #prints user age+1
#f-strings use {} to print stored value and is used for cleaner output
print(f"Next year, you will be {age+1} years old") 

score = int(input("What is your score this semester let me grade you?  "))
if score >= 70:
    print("Great job, you got an A!")
elif score >= 60:
    print("You did great, you got a B!")
elif score >= 50:
    print("You can do better , you got a C")
else:
    print("You are repeating this semester, you failed!")

a = int(input("give me one number  "))
b = int(input("give me another number  "))
num = a + b
print(num)

#if checks all the variables that are true and runs them
if(2 > 2):
    print("a")
if(2 < 5):
    print("b")
if(2 == 2):
    print("c")
if(2 <= 2):
    print("d")
else:
    print("not true")
#elif only prints the first command that is true and stops the code
if(4 == 6):
    print("e")
elif(3 == 3):
    print("f")
elif(6 < 7):
    print("g")
else:
    print("phew")

#assigning each variable a value
a = "Maryam" 
b =  "is a"
c = "med student"
print(a,b,c)

name = "Maryam" ; age = 14 #writing multiple statements on a single line 
print(age)

#Examples of inbuilt data types in python
a = "Hello, World" #string
b = 5 #integer
c = 20.5 #floating point
d = 4j #complex number
f = [1, 2, 3, 4, 5] #list
g = (1, 2, 3, 4, 5) #tuple
h = {1: "one", 2: "two", 3: "three"} #dictionary
i = range(5) #range
j = {1, 2, 3, 4, 5} #set
k = frozenset({1, 2, 3, 4, 5})
l = True #boolean
m = b'Hello' #bytes
n = bytearray(5) #bytearray
o = memoryview(bytes(5)) #memoryview
p = None #NoneType

print(a, b, c, d, f, g, h, i, j, k, l, m, n, o, p)

iimports random numbers
#prints random numbers from 1 to 20
print(random.randrange(1, 20)) 

#Guess the number game
import random
import time
print("Welcome!")
time.sleep(0.3)
secret_num = random.randint(1, 20)
attempt = 0
max_attempt = 5

while attempt < max_attempt:
    guess = int(input("Guess a number between 1 and 20: "))
    
    if guess < secret_num:
        print("Too low! ")
    elif guess > secret_num:
        print("Too high! ")
    else:
        print(f"You got {secret_num} which is the correct number! ")
        break

    attempt += 1

if attempt == max_attempt and guess == secret_num:
    print(f"Game is over. The number is {secret_num}")
"""

numbers = {
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine",
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen",
    20: "twenty"
}
num = int(input("Enter a number from 1 to 20:  "))

if num in numbers:
    print(numbers[num])
else:
    print("Invalid input")
