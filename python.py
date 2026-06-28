#Applied Machine Learning Analyst | Data Scientist (Entry level)
#PYTHON PROGRAMMING (OOP's)


'''data = [
    {"name": "Ali", "age": 25, "city": "Lahore"},
    {"name": "Sara", "age": 22, "city": "Karachi"},
    {"name": "Ahmed", "age": 30, "city": "Islamabad"},
]
# while
# for
# break and continue
# nested loop

a = input("enter str: ")
print(f"Result: {a}")
print("Result: ",a) 

for item in data:
    print(f"{item['name']}\t{item['age']}\t{item['city']}")

a =("1.7")
print(a)
print(type(a))

string = input("Enter string: ")
print(string , str)
integer = input("Enter integer: ")
print(integer , int)
floa = input("Enter float value: ")
print(floa , float)
bolean = input("Enter boolean value(True/False): ")
print(bolean , bool)



string = input("Enter string: ")
print(string)
print(str)
integer = input("Enter integer: ")
print(integer)
print(int)
floa = input("Enter float value: ")
print(floa)
print(float)
bolean = input("Enter boolean value(True/False): ")
print(bolean)
print(bool)

a = "Subhan"
print(a[0:6])
print(len(a))
print(type(a))

a = "ny mane is subham."
b = a.replace("n","#").replace("m","n").replace("#","m")
print(b)
a = {
    'name' : 'subhan',
    'age': 19,
}
print(a)
print(type(a))

name = input("What is your name? ")
print("Welcome",name,)
input("How can we help you? : ")
print(" Ok Please com.")
age = int(input("what is your age? : "))
print("Accepted")
input("where is your from? : ")
Qualification = input("what is your Qualications: ")
print("Very Good")
print("You are Hired.")
int(input("Give us your Contact number? : "))
print("we will contact as soon.")
input("thanks. ")

marks = input("marks: ")

if(marks >= "90"):
    print("A*")
elif(marks >= "80"):
    print("A")
elif(marks >= "70"):
    print("B")
elif(marks >= "60"):
    print("C")
elif(marks >= "50"):
    print("D")
elif(marks >= "33"):
    print("E")
else:
    print("Fail")

print(27*3)
print(2**2)

name = input("enter name: ")
age = input("enter age: ")
marks = input("enter marks: ")

print("Welcome: ",name,)
print("age: ",age,)
print("marks: ",marks,)

a = int(input("enter first num: "))
b = float(input("enter second num: "))

print("sum = ",a +b)

name = input("whats your name: ")
print("WELCOME: ",name,)
age = input("Whats your age: ")
print("Nice.")
Qualification = input("Whats your Qualification: ")
print("Very Good and Excellent job.")
print("You are Hired! ")
input("please give us your Contact num.")
print("Ok")
input("thanks: ")

a = "ny mane is subham."
b = a.replace("n","#").replace("m","n").replace("#","m")
print(b)

input("What's your name : ")
print("So, Malik Subhan.")
input("What is your age and where you are belong where? ")
print("Wow nice,,")
input("What is your Qualifications? ")
print("Great.")
input("What is your skills set. ")
print("Good.")
input("and your experience?")
input("Ok, Malik Subhan\nWe will send your job permit mail as soon.")
print("Thank you!")

input("Receptionist :\nHow can I help you Sir? ")
input("Ok, I'm talking to interview and you please wait.")

input("Excuse me Sir!\tPlease go for interview call. ")
input("Thanks! ")
input("")
print("Please, Come ")

input("" )
print("Good morning...\nPlease Sit! ")
input("So, What's your name and tell about your personal intro: ")

print("Umm, Ok So Malik Subhan,")
input("What's your Qualification Skills set? ")
print("Uh, Great Job!")

input("How many experience actually are? ")
print("Nice job, Malik Subhan.")

print("Your skill set and Great qualification and years of experiences very valuable in actually!")
input("We are glad that you hired own company. ")
input("We will send your job permit mail as soon. ")
print("Ok you are hired and I hope you will work hard and success journey our tech.")
input("Thank you, Young man.\tYou may go now. ")
print("Good Luck!")

marks = "32"

if(marks >= "80"):
    print("A*")
elif(marks >= "70"):
    print("A")
elif(marks >= "60"):
    print("B*")
elif(marks >= "50"):
    print("C")
elif(marks >= "40"):
    print("D")
elif(marks >= "33"):
    print("E")
else:
    print("Fail")

marks = input("Student Marks: ")
#conditional stat..
if(marks >= "80"):
    print("A*")
elif(marks >= "70"):
    print("A")
elif(marks >= "60"):
    print("B*")
elif(marks >= "50"):
    print("C")
elif(marks >= "40"):
    print("D")
elif(marks >= "33"):
    print("E")
else:
    print("Fail")



gender = input("Enter your gender (male/female/others): ").lower()
age = input("enter age (male 18 or above, females 20 or above, others 18 or above): ")
citizenship = input("enter citizenship(Pakistani males, fmales pakistani or Overseas Pakistani): ").capitalize()

if gender == "male":
    if age >= "18":
        if citizenship == "Pakistani" or citizenship == "Pakistan":
            print("You're (male) eligible for vote.")
        else:
            print("Only Pakistani males can elect vote.")
    else:
        print("males must be 18 yrs or above.")

elif gender == "female":
    if age >= "20":
        if citizenship == "Pakistani" or citizenship == "Overseas Pakistani" or citizenship == "Pakistan":
            print("You're (female) eligible for vote! ")
        else:
            print("only pakistani or overseas pakistani can elect vote.")
    else:
        print("Females age must be 20 or above.")

else:
    print("Please enter male/female Gender.")

a = 0 and 1
b = 1 and 0
c = 0 and 0
d = 1 and 1
print(a)
print(b)
print(c)
print(d)

print(' ')

a = 0 or 1
b = 1 or 0
c = 0 or 0
d = 1 or 1
print(a)
print(b)
print(c)
print(d)

print(' ')

a = not(0 and 1)
b = not(1 and 0)
c = not(0 and 0)
d = not(1 and 1)
print(a)
print(b)
print(c)
print(d)

print(' ')

a = not(0 or 1)
b = not(1 or 0)
c = not(0 or 0)
d = not(1 or 1)
print(a)
print(b)
print(c)
print(d)

a = "Malik"+ (" ") +"Subhan"
print(a)

b = ("malik"+"subhan")
print(b)

c = "mal" + "ik"
print(c)
print(len(c))

print("mal" + "ik.")

a = ("mal"+"ik" )
print(a)
print(len(a))

b = ("sub" + "han")
print(b)
print(len(b))

a = "apnacollege"
print(len(a))
print(a[10])

a = "malik subhan"
print(len(a))
print(a[6:])

a = "i'm a boy."
print(len(a))
print(a[9])

b = "i'm Alii."
print(len(b))
print(b[0:8])

char = "my name is Malik Subhan. I'm a boy and I had passed Fsc pre-engineering from govt.college Grw."
print(char.endswith("."))

str = ("my name is subhan. and I also a Student")
print(str.capitalize())

str = ("ny mane is subham amd I also a studemt.")
strr = str.replace("n","#").replace("m","n").replace("#","m")
print(strr)

a = "my name is Malik Subhan. I'm a Subhan and I had passed Fsc pre-engineering from govt.college Grw."
print(a.count("Subhan."))
print(a.count("Subhan"))

food = input("What will you Eat?---> ")

if(food == "Chicken Biryani"):
    print("Yes!")
if(food == "Pappan ka Palao"):
    print("Yess")
if(food == "Bengan"):
    print("Absolutely Not^")
elif(food == "naan nihari"):
    print("Why not!")
elif(food == "Teenday"):
    print("No")
elif(food == "Gosht"):
    print("Instantly ")
else:

gender = input("Enter your gender (male/female) : ").lower()
age = input("Enter your age for male 18,female 20: ")
citizenship = input("Enter your citizen (Pakistani or oversees Pakistani): ").upper()

print(f"Gender: ", gender)
print(f"Age: ", age)
print(f"Citizen: ",citizenship)

if gender == "male":
    if age >= "18":
        if citizenship == "Pakistani" or citizenship == "oversees Pakistani":
            print("You (male) are eligible for vote!")
        else:
            print("Only Pakistani and oversees Pakistani can elect vote.")
    else:
        print("Age must be 18 for male, and 20 for female.")

elif gender == "female":
    if age >= "20":
        if citizenship == "PAKISTANI" or citizenship == "OVERSEES PAKISTANI":
            print("You (female) are elible for vote.")
        else:
            print("Only Pakistani and oversees Pakistani can elect vote")
    else:
        print("Age must be 18 for male, and 20 for female.")
else:
    print("Enter male/female!")

    (".....NO")

a  = ("alii", 873, "talha", 820,  )
print(a)

Subhan = ["Phy",54,"Che",51,"Math",53,"Bio",44]
print(Subhan)
print(len(Subhan))
print(type(Subhan))

a = [9,8,7,6,5]
(a.sort())
print(a)

b = [1,2,3,4,5,6]
b.sort(reverse=True)
print(b)

a = [1,2,3,4,5]
a.pop()
print(a)
#append and pop are opposite in List:
a = [1,2,3,4,5]
a.append(6)
print(a)

a = ("Subhan",90,"Alii",876)
print(a)
print(len(a))
print(type(a))

b = (1,2,3,"a")
print(b.index("a"))

b = (1,2,"a",3,"a")
print(b.count("a"))

dict = {
    "subhan" : 873,
    "Subjects" : {
        "physics" : 54,
        "Chemistry" : 51,
        "math" : 53,
        "Biology" :44,
    }
}

print(dict)
print(dict.keys())
print(type(dict))

Marks = {
    "phy" : 54,
    "marks" : {
        "che" : 51,
    }
}

print(Marks.keys())
print(Marks.values())

Car = {
    "Brand" : "G_Weagon",
    "Color" : "Blue",
    "Rs:/" : 50000000,
    "Type" : "Automatic",
    "Company" : "Toyota",
    "Features" : {
        "Stearing" : "Comfort",
        "Brake" : "Portable",
        "Gears" : "Auto_system",
        "Seats" : "Four soft seats",
        "Dicky" : "large place",
        "Windows" : "Mirrors and easiest",
        "tyres" : "wheals are strong for load",
        "under area" : {
            "engine" : "electricity system",
            "Design" :{
                "attractive" : "high octan paint"
            }
        }
    }
}
print(Car.keys())
print(Car.values())
Car.update({"air pollution":"Nothing"})
print(Car)
print(Car.items())

Subhan_9 = {
    "physics" : 54,
    "Chemistry" : 51,
    "Math" : 53,
    "Bio" : 44,
    "Total marks" : 505,
    "Obtained marks" : 410,
    "Subhan_10" : {
        "Physics" : 38,
        "Chemistry" : 39,
        "Math" : 61,
        "Bio" : 42,
        "Practicals" : {
            "Physics" : 25,
            "Chemistry" : 24,
            "Bio" : 29,
            "Total marks" : 1100,
            "Obtained marks" : 873,
        }
    }
}
(Subhan_9.get("Alii"))
print(Subhan_9)

Subhan_9_class = {
    "phy" : 54,
    "che" : 51,
    "math" : 53,
    "bio" : 44,
    "Total marks" : "410 out of 505",
    "Talha" : {
        "phy" : 58,
        "che" : 55,
        "math" : 65,
        "bio" : 53,
        "total marks" : "554 out of 505",
        "Taqi" : {
            "phy" : 54,
            "che" : 51,
            "Comp" : 40,
            "math" : 68,
            "total marks" : "432 out of 495",
            "Abdullah" : {
                "phy" : 44,
                "che" : 33,
                "math" : 55,
                "bio" : 45,
                "total marks" : "375 out of 505",
                "Zubair" : {
                    "phy" : 45,
                    "che" : 55,
                    "math" : 66,
                    "bio" : 33,
                    "total marks" : "406 out of 505",
                }
            }
        }
    }
}
print(Subhan_9_class.get("Subhan_10_class"))
print(len(Subhan_9_class))
print(type(Subhan_9_class))
print(Subhan_9_class)

a = subhan = {
    "a" : 2,
    "b" : {
        "c":7,
    }
}
print(a.get("b"))
print(a)
print(type(a))
print(len(a))

set = {"Subhan",93,"Abdullah",90,67887}
print(set)
print(type(set))

a = {0,9,8,7,6}
b = (5,3,6,8)
print(a.union(b))
print(a.intersection(b))

c = {"dmuhdkuh"}
print(c.clear())

#LOOPS --> Repeat instructions:.

# a = 1
# while True:
#     print(a)
#     a+=1
 
# a = 1
# while a<=10:
#     print(a)
#     a+=1

# a = 10
# while a>=1:
#     print(a)
#     a-=1

# a = 1
# while a<=10:
#     print(a*2)   
#     a+=1
# a = 2
# while a<=20:
#     print(a)     
#     a+=2
# a =80
# while a>=2:
#     print(a)     
#     a-=2
# a = 40
# while a>=2:
#     print(a*1)
#     a-=2

# a = 1
# while a<=7:
#     print(a)
#     a+=2

# a = 79
# while a >= 1:
#     print(a)
#     a-=2

a = 1
while True:
    print(a)
    a+=1
 
a = 1
while a<=10:
    print(a)
    a+=1

a = 10
while a>=1:
    print(a)
    a-=1

a = 1
while a<=10:
    print(a*2)   
    a+=1
a = 2
while a<=20:
    print(a)     
    a+=2
a =80
while a>=2:
    print(a)     
    a-=2
a = 40
while a>=2:
    print(a*1)
    a-=2

a = 1
while a<=7:
    print(a)
    a+=2=
a = 79
while a >= 1:
    print(a)
    a-=2

For Loops:
a = ("Subhan","Alii")
for char in a:
    print(a)

#Range:.
#starting value -->Ending value-->Step size:.

for str in range (1,11,2):
    print(str)

for float in range (0,20,3):
    print(float)

#Function and Recursions:.

# 1 ="uae,golden visa,peak in august,Linkedin,bayt,dubaiCareers,Glassdoor"
# 2 = "singapore,Linkedin,JobsCentral,Glassdoor"
# 3 = "Qatar,Linkedin,bayt"
# 4 = "SA,Iqama-->>residence permit,"

def calc_sum(a,b):
    sum = a+b
    print(sum)
    return sum

calc_sum(5,2)
calc_sum(786,3)
calc_sum(786,7)

def calc_sum(a,b,c):
    sum = a+b+c
    print(sum)

calc_sum(1,2,3)
calc_sum(2,2,2)

def calc_sub(a,b):
    c = a-b
    print(c)
    return c

calc_sub(3,2)
calc_sub(3,1)
calc_sub(8,7)
calc_sub(3,2)
calc_sub(3,1)
calc_sub(8,7)

def calc_sum(a,b,c,d):
    m = a+b+c+d
    print(m)
    return m

calc_sum(3,4,1,2)
def calc_sum(a,b):
    sum=a+b
    print(sum)
    return sum

calc_sum(756,44,)
calc_sum(756,45)
calc_sum(566565,656576)
calc_sum(756,44,)
calc_sum(756,45)
calc_sum(566565,656576)

def calc_sum(a,b=1):
    p = a+b
    print(p)

calc_sum(1)
------------------------
def calc_sum(a,b,c=None):
    if c is None:
        c = 0
    print(a+b+c) 
#in this type of function only those values are execute whose we write in def "calc_sum" but it's title tough. 
calc_sum(1,2)
calc_sum(1,1,1)
calc_sum(1,1,1)
#-----------------------
def calc_sum(*a):
    print(sum(a))
#in this type of function we get output for multuple values add substract..simple def calc_sum(*a) but only one argument is write in bracket with the sign of
calc_sum(1,1,1,1,1,1)
calc_sum(1,2,1,1,1,1,1)
calc_sum(1,1,1,1,1,1,1,1,1,1,1,1,1,1)
#-----------------------
def calc_mult(a,b,c):
    x = a*b*c
    print(x)

calc_mult(2,2,2)
-----------------------
def calc_mult(a,b,c,d):
    mult = a*b*c*d
    print(mult)

calc_mult(1,3,3)
-----------------------
def calc_prod(a,b,c,d,e,f,g,h):
    m = a*b*c*d*e*f*g*h
    print(m)

calc_prod(2,2,2,2,1,1,1,1)
------------------------
def calc_sum(a,b):
    x = a+b
    print(x)
    return x

calc_sum(2,2)
print(type(calc_sum))
------------------------
def calculate(*args, operation):
    if operation == 'sum':
        result = sum(args)
    elif operation == 'minus':
        result = args[0]
        for i in range(1, len(args)):
            result -= args[i]
    elif operation == 'multiple':
        result = 1
        for i in args:
            result *= i
    elif operation == 'divide':
        result = args[0]
        for i in range(1, len(args)):
            if args[i] != 0:
                result /= args[i]
            else:
                return "Error: Division by zero"
    else:
        return "Error: Invalid operation"
    return result

print(calculate(10, 2, 3, operation='sum'))  
print(calculate(10, 2, 3, operation='minus'))  
print(calculate(10, 2, 3, operation='multiple'))  
print(calculate(10, 2, 3, operation='divide'))

#OOOOOOOOO0000000000000PPPPPPPPPPPPPPPPPPPSSSSSSSSSSSSSSSSSSSSSSS:.

class Students:
    ins_name = "Apex College."

    def __init__(self,name,marks,subject,Class):
        self.name = name 
        self.marks = marks
        self.subject = subject
        self.Class = Class
        
        print("\\Exams Report of students.\\")

    def hello(self):
        print("Very good performance and student has been \"Passed\".")

    def helo(self):
        print("Good \"Ali\" has been passed")

    def hallo(self):
        print(self.name , "declare \"Fail\".")
print(" ")
s1 = Students("Subhan.","marks--> 98","Subject--> DSA","Class--> B.S CS")
print(s1.name)
print(s1.marks)
print(s1.subject)
print(s1.Class)
print(s1.ins_name)
s1.hello()

print(" ")

s2 = Students("Ali.","marks--> 90","Subject--> Physics","Class--> B.S CS")
print(s2.name)
print(s2.marks)
print(s2.subject)
print(s2.Class)
print(s2.ins_name)
s2.helo()

print(" ")

s3 = Students("Ahmed.","marks--> 19","Subject--> Math","Class--> B.S CS")
print(s3.name)
print(s3.marks)
print(s3.subject)
print(s3.Class)
print(s3.ins_name)
s3.hallo()


class Bikes:
    name = "Honda 70."
    color = "red."
    price = "0000."
    capacity = "45km."

bike_1 = Bikes()
print(bike_1.name)
print(bike_1.color)
print(bike_1.price)
print(bike_1.capacity)

class Boy:
    name = "Subhan"

b1 = Boy()
print(b1)
print(b1.name)
print(type(Boy))

class Car:
    name = "Honda"
    price = "1,62000"

car1 = Car()
print(car1.name)
print(car1.price)

class Students:
    clg_name = "ABC"

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
        print("Adding new student in database.")

s1 = Students("Subhan",99)
print(s1.name,s1.marks)

s2 = Students("Alii",98)
print(s2.name,s2.marks)

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avrg(self):
        sum = 0
        for value in self.marks:
            sum+=value
        print("Hi",self.name,"your avrg score is:",sum/3)

s1 = Student("Student",[89,78,98])
s1.get_avrg()

s2 = Student("Alii",[56,53,34])
s2.get_avrg()

class Car:
    def __init__(self):
        self.name = "Mercedess"
        self.color = "black"
        self.price = 00
    print("New Gercey.")

c1 = Car()
print(c1.name)
print(c1.color)
print(c1.price)

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    print("Apex clg")

s1 = Student("Subhan",98)
print(s1.name,s1.marks)

class Students:
    def __init__(self,name,marks,fees):
        self.name = name
        self.marks = marks
        self.fees = fees
    print("Apex University.")

s1 = Students("Subhan",98,1000)
print(s1.name,s1.marks,s1.fees)

class Students:
    def __init__(self,name):
        self.name = name
        print("Apex uni.")

s1 = Students("Subhan.")
print(s1.name)

s2 = Students("Alii.")
print(s2.name)

class Students:
    ins_name = "From Apex Uni."

    def __init__(self,name,marks,fees,funds):
        self.name = name
        self.marks = marks
        self.fees = fees              #class
        self.funds = funds
        print("New Student")

s1 = Students("Subhan",99,1200,2.5)
print(s1.ins_name)
print(s1.name)
print(s1.marks)
print(s1.fees)
print(s1.funds)         #objects
s2 = Students("Alii",88,1500,2.7)
print(s2.ins_name)
print(s2.name)
print(s2.marks)
print(s2.fees)
print(s2.funds)

class Car:
    cc = "1600-CC"

    def __init__(self,name,color,price):
        self.name = name 
        self.color = color 
        self.price = price
        print("Blue_print of Autos.")

c1 = Car("Honda","Blue",111222)
print(c1.name, c1.color, c1.price)
print(c1.cc)

c2 = Car("Hayundai","Black",112233)
print(c2.name, c2.color, c2.price)
print(c1.cc)


class Students:
    ins_name = "TEVTA"

    def __init__(self,name,marks,college):
        self.name = name
        self.marks = marks
        self.college = college

    def abc(self):
        print("Welcome",self.name)

    def abd(self):
        print("Well done",self.marks)

    def abe(self):
        print("Good",self.college)

s1 = Students("Subhan",98,"Govt.")
print(s1.name)
print(s1.marks)
print(s1.college)
print(s1.ins_name)
s1.abc()
s1.abd()
s1.abe()

class Students:

    ins_name = "Apex University."
    x = "Student has been Passed"

    def __init__(self,name,grade,subject,marks):
        self.name = name
        self.grade = grade
        self.subject = subject
        self.marks = marks
        print("Status of Students in Database.")

    def hello(self):
        print("Excellence Performance.",self.marks)

    def helo(self):
        print("Very Good perform.",self.marks)

    def hallo(self):
        print("Good perform.",self.marks)

s1 = Students("name-->Subhan.","grade-->12_Standard.","subject-->Programming.","marks-->98.")
print(s1.ins_name)
print(s1.name, s1.grade, s1.subject, s1.marks)
s1.hello()
print(s1.x)

s2 = Students("name-->Ali.","grade-->12_standard.","subject-->Applied Physics.","marks-->85.")
print(s2.ins_name)
print(s2.name, s2.grade, s2.subject, s2.marks)
s2.helo()
print(s2.x)

s3 = Students("name-->Ahmed.",'grade-->12_standard.',"subject-->Maths.","marks-->89.")
print(s3.ins_name)
print(s3.name, s3.grade, s3.subject, s3.marks)
s3.hallo()
print(s3.x)

class Student:

    @staticmethod
    def hello():
        print("Wellcome bro!")   #In this method if we shouldn't write "self or so in __init__() barckets, then write first @staticmethod."

w1 = Student()
w1.hello()

#Abstraction:

#hiding the unnessesery details.

#Encapsulation:
class Students:
    ins_name = "TEVTA"

    def __init__(self,name,marks,college):
        self.name = name
        self.marks = marks
        self.college = college

    def abc(self):
        print("Welcome",self.name)

    def abd(self):
        print("Well done",self.marks)

    def abe(self):
        print("Good",self.college)

s1 = Students("Subhan",98,"Govt.")
print(s1.name)
print(s1.marks)
print(s1.college)
print(s1.ins_name)
s1.abc()
s1.abd()
s1.abe()

class Students:
    @staticmethod
    def hello():
        print("student Passed")

    @staticmethod
    def helo():
        print("student Failed")

class Student(Students):
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

p1 = Student("subhan",99)
print(p1.name)
print(p1.marks)
p1.hello()

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

s1 = Student("Subhan",98)
print(s1.name)
print(s1.marks)
del s1
print(s1) #error

class Student:
    def __init__(self,name):
        self.name = name

s1 = Student("Subhan")
print(s1.name)
del s1.name
print(s1.name)

#Private Attributes: (__accpass) now it's private not accessable in objects:
class Account:
    def __init__(self,acc_no,acc_pass):
        self.acc_no = acc_no
        self.__acc_pass = acc_pass

a1 = Account(11223344,122776)
print(a1.acc_no)
print(a1.__accpass)

class Car:
    def __init__(self,name):
        self.name = name

    def __hello(self):
        print("welcome")

    def helo(self):
        self.__hello()

p1 = Car("Mercedees")
p1.__hello()
print(p1.name)
print(p1.helo())

#inheritance:      Derived parents to childs Travel one class to another'''

# Hackathon
#  Backend Development
#  Frontend Development  
#  Database Development  
#  Full Stack Development  
#  Network Architecture  
#  Android Development  
#  iOS Development  
#  System Administration  
#  Quality Assurance  
#  Data Architecture  
#  Game Design and Development  
#  Cyber Security  
#  ERP  
#  UI/UX  
#  Graphic Designing  
#  Machine Learning  
#  Data Engineer  
#  DevOps  
#  Cloud Computing  
#  AR/VR  
#  IoT  
#  Blockchain  
#  System Design

'''class Students:

    x = ("Adding new Student in database.")

    def __init__(self,Name,Marks,Subjects):
        self.name = Name
        self.marks = Marks
        self.subjects = Subjects
        
    print("\n\"Apex University\"")

s1 = Students("\nSubhan Malik","80\\100","Programming Fundamentals\n")
print(s1.x)
print(s1.name)
print(s1.marks)
print(s1.subjects)


class Students:
    ins_name = "Apex College."

    def __init__(self,name,marks,subject,Class):
        self.name = name 
        self.marks = marks
        self.subject = subject
        self.Class = Class
        
        print("\\Exams Report of student\\")

    def hello(self):
        print("Very good performance and student has been \"Passed\".")

    def helo(self):
        print("Good \"Ali\" has been passed")

    def hallo(self):
        print(self.name , "declare \"Fail\".")
print(" ")
s1 = Students("Subhan.","marks--> 98","Subject--> DSA","Class--> B.S CS")
print(s1.name)
print(s1.marks)
print(s1.subject)
print(s1.Class)
print(s1.ins_name)
s1.hello()

print(" ")

s2 = Students("Ali.","marks--> 90","Subject--> Physics","Class--> B.S CS")
print(s2.name)
print(s2.marks)
print(s2.subject)
print(s2.Class)
print(s2.ins_name)
s2.helo()

print(" ")

s3 = Students("Ahmed.","marks--> 19","Subject--> Math","Class--> B.S CS")
print(s3.name)
print(s3.marks)
print(s3.subject)
print(s3.Class)
print(s3.ins_name)
s3.hallo()

class Students:

    x = ("Adding new Student in database")

    def __init__(self,Name,Marks):
        self.name = Name 
        self.marks = Marks
        print("\nApex University.")

s1 = Students("\nSubhan","80\\100")
print(s1.x)
print(s1.name)
print(s1.marks)

class Students:
    @staticmethod
    def hello():
        print("ABC")

Students.hello()

class Students:

    x = ("Adding new students in database.")
  
    def __init__(self,Name,Marks):
        self.name = Name
        self.marks = Marks
    print("\nApex UNIVRSITY")

    def hello(self):
        print("\'Candidate Passed\'")
    def helo(self):
        print("\'Fail\'")

s1 = Students("\nSubhan","80\\100")
print(s1.x)
print(s1.name)
print(s1.marks)
s1.hello()

s2 = Students("\nAli","36\\100")
print(s2.name)
print(s2.marks)
s2.helo()
print(' ')

class Students:
    @staticmethod
    def hello():
        print("MALIK SUBHAN")

Students.hello()

class Students:
    def __init__(self,Name , Marks):
        self.name = Name
        self.marks = Marks

s1 = Students("Subhan","80\\100")
print(s1.name)
del(s1.name)

class Accounts:
    def __hello(self):
        print("23255")

    def helo(self):
        self.__hello()

s1 =Accounts()
print(s1.helo())

class Students:
    @staticmethod
    def hello():
        print("Static Method")

Students.hello()

class Students:

    print('\nAdding new Student in Database.')

    def __init__(self,name,classs,roll_no,subject,marks):
        self.name = name 
        self.classs = classs
        self.roll_no = roll_no 
        self.subject = subject
        self.marks = marks
    
    ins_name = ("Institute: APEX UNIVERSIY.\n")

    def hello(self):
        print("Student has been passed.")

    def helo(self):
        print('Student not admissionable.')

    def hallo(self):
        print("Good Performance.\n")

s1 = Students("Name: Subhan","Class: BSCS ||","Roll no: 24010","Subject: JAVA OOPS","Marks: 89\\100")
print(s1.ins_name)
print(s1.name)
print(s1.classs)
print(s1.roll_no)
print(s1.subject)
print(s1.marks)
s1.hello()
s1.hallo()


class Students:

    def __init__(self,name,marks):
        self.name = name 
        self.marks = marks 

    def hello(self):
         print("Adding new Student in database.")
    
s1 = Students("Subhan","80\\100")

s1.hello()
print(s1.name )
print(s1.marks)
del(s1.name)
print(s1.name)
print(type(Students))

class Students:

    def __hello(self):
        print("ABC")

    def helo(self):
        self.__hello()

a1 = Students()
print(a1.__hello)
print(a1.helo())

class Students:
    def __init__(self,name):
        self.__name = name 

    def hello(self):
        return self.__name
    
    def hallo(self,new):
        self.__name = new

s1 = Students("Alii")
print(s1.hello())

s1.hallo("Alii")
print(s1.hello())

class Students:
    def __init__(self,name):

        self.__name = name

    def helo(self):
        return self.__name

    def halo(self,new):
        self.__name = new
                                    #both cover private => attribute's name and also a method

    def __hello(self):
        print("KUG")

    def hallo(self):
        self.__hello()

s1 = Students("Subhan")
print(s1.helo())
s1.halo("Malik")
print(s1.helo())

s1.hallo()
'''


#AAAAAAAAAAAWWWWWWWWWWFFFFFFFFEEEEEEEEERRRRRRRRRRRAAAAAAA:

'''man = "walk"
if man == "walk" and man != "flashing":
    print("go")
else:
    print("stop")'''

# HIGHER ORDER FUNCTIONS:

'''itrate most important for higher order function like "tuple,list,set etc......"

PRINT vs RETURN:
PRINT! In (print) get output as coloumn
RETURN! In return x get output as any form of function such as list---> output: [1,2,3,4]

Function vs Method:
FUNCTION! In functions two types built in(print, len, type ....) and user defined functions(customize def)..
METHOD! To Methods write in OOPS class and objects only...


def add(x):
    return x*2

num1 = [1,2,3,4,5]
num2 = list(map(add,num1))
print(num2)

def even(x):
    return x%2==0

num1 = [1,2,3,4]
num2 = list(filter(even,num1))
print(num2)

def odd(x):
    return x%2!=0

num1 = [1,2,3,4,5,5]
num2 = list(filter(odd,num1))
print(num2)

a = ("Subhan","Alii","Malik")
b = ("x","y","z")
c = tuple(zip(a,b))
print(c)

from functools import reduce
def hello(x,y):
    return x*y

num = [2,3,4,5,6,7]
num2 = reduce(hello,num1)
print(num2)

from functools import reduce
def hello(x,y):
    return x-y

num1 = [9,8,7,6,5,4]
num2 = reduce(hello,num1)
print(num2)

from functools import reduce
def hello(x,y):
    return x/y

num = [1,2,3,4]
num2 = reduce(hello,num)
print(num2)'''

# USER DEFINED:

'''def hello(name):
    return f"Hello {name}"

s1 = hello("SUbhan")
print(s1)

def square(x):
    return x*2

a = [1,2,3,4]
b = list(map(square,a))
print(b)

def square(x):
    print(x*2)

a = (1,2,3,4)
b = [1,2,3,4]
c = tuple(map(square,a))

print(" ")

d = list(map(square,b))
print(c)
print(d)

def even(x):
    return x%2==0

a = (1,2,5,5,7,8,9,11,2,3,5,)
b = tuple(filter(even,a))
print(b)

def even(x):
    return x%2!=0

a = (1,2,5,5,7,8,9,11,2,3,5,)
b = tuple(filter(even,a))
print(b)

a = ("Subhan","Alii")
b = (1,2,3)
pair = tuple(zip(a,b))
print(pair)
              or
def pair(a, b):
    return a,b

a = ("Subhan","Alii")
b = 1,2
print(tuple(zip(a,b)))'''

#DECORATOR

'''def shutt_dec(func):
    def wrapper():
        print("Open Laptop.")
        func()
        print("Shut down Laptop.")
    return wrapper

@shutt_dec
def work_dec():
    print("Work Processing.")
work_dec()



def log_success(func):
    def wrapper():
        print("Please login")
        func()
        print("Login Successfully")
    return wrapper

@log_success
def det():
    print("Enter your login details.")
det()

def money_withdraw(func):
    def wrapper():
        print("Money Deposit.")
        func()
        print("Money Successfully Withdrawl.")
    return wrapper

@money_withdraw
def pswrd():
    print(input("Please Enter your password: "))
    password= 122776
    if(password == 122776):
        print("OK!")
    else:
        print("Invalid password")
pswrd()

def duwa(func):
    def wrapper():
        print(" Wazu.")
        func()
        print(" Duwa.")
    return wrapper

@duwa
def namaz_dec():
    print("\'Namaz\'")
namaz_dec()

def out_dec(func):
    def wrapper():
        print("Please Enter.")
        func()
        print("Out.")
    return wrapper

@out_dec
def work():
    print("Working.")
work()

def succ_dec(func):
    def wrapper():
        print("Please Login to access.")
        func()
    return wrapper

@succ_dec
def det_dec():
    e = input("Enter Email: ").lower()
    p = input("Enter password: ")
    if e == "maliksubhan789z@gmail.com" or e == "maliksubhan789z":                  <==#MUCH VIP DECORATOR:
          if p == "122776qW":
            print("Login Successful.")
    else:
        print("Invalid! Please enter correct, while \'forgot\'")
det_dec()



'''

#FILE I/0:

'''f = open("p.py","r")
data = f.read()
print(data)
f.close()

f = open("p.py","w")
f.write("I'm learning machine Learning.")
f.close()

f= open("p.py","a")
f.write("kckwiuuwcw")
f.close()

import os
os.remove("p.py")

#EXCEPTION HANDLING:.#

#logging, graceful degradation, error monitoring, aur user input validation


NameError = variable's name not exist write.
TypeError = String and int are mixup or divide or add.
ValueError = In data type int but we write in input as string. Necessary: write as int,str...
ZeroDivisionError = 1/0
IndexError = x = "subhan"--> 5 but we write in --> y = x[7].


try:
    a = input("enter: ")
    b = 20/a
    print(f"Result: {b}")
except TypeError:
    print("Str != int")
except ValueError:
    print("only integer.")
finally:
    print('program executed')

try:
    a = int(input("enter: "))
    print(a)
except Exception as e:
    print(f"An error occured: {e}")
finally:
    print("Always will run program if exist any error.") 


# POLYMORPHISM:.

class P1:
    name = "Subhan"

class P2(P1):
    surname = "Alii"

class P3(P2):
    nickname = "Malik"

class P4(P3):
    F_name = "Khalid"

p1 = P4()
print(p1.nickname)
print(p1.name)
print(p1.surname)
print(p1.F_name)


#SUPER METHOD:. 
              #To access the parent class (self.name).attributes for use super() method!

class Students:
    def __init__(self,name):
        self.name = name

class S2(Students):
    def __init__(self,name,surname):
        self.surname = surname
        super().__init__(name)

class S3(S2):
    def __init__(self,name,surname,nickname):      # <<<=== Much VIP Program:
        self.nickname = nickname
        super().__init__(name,surname)

class S4(S3):
    def __init__(self,name,surname,nickname,fname):
        self.fname = fname
        super().__init__(name,surname,nickname)

s1 = S4("Subhan","malik","Ali","Khalid")

print(s1.name)
print(s1.surname)
print(s1.nickname)
print(s1.fname)


class Dog:
    def hello(self):
        print("Baow")

class Cat:
    def hello(self):
        print("meow")

class Sparrow:
    def hello(self):
        print("Cheow")

animals = [Dog(), Cat(), Sparrow()]

for animal in animals:
    print(animal.sound())

...................

class Duck:
    def speak(self):
        print("Quack quack!")

class Dog:
    def speak(self):
        print("Bark bark!")

class Cat:
    def speak(self):
        print("Meow!")

def make_it_speak(animal):
    animal.speak() 

d = Duck()
dog = Dog()
c = Cat()

make_it_speak(d)    
make_it_speak(dog)  
make_it_speak(c)

from datetime import date
print(date.today().strftime("%d-%m-%Y")) '''

# API's & MODULES In PYTHON:
# REST API (It's a tool like concept=> Soap or GraphQL..)


# import requests

# req = requests.get("http://api.freeapi.app/api/vl/public/randomusers/users/random")
# print(req.json())

# iWfGIAgD7HRokDd







# key = int(input("Enter key: "))
# plain_text = input("Enter text: ")
# cipher = " "
# for c in plain_text:
#     if c.isalpha():
#         cipher += chr((ord(c.upper()) - 65 + key) % 26+65)
# else:
#     cipher += c
# print("Encrypted text: ",cipher)


# plan_text = input("Enter text: ")
# key = int(input("Enter key: "))
# choose = input("Please select: \n"
#                "1.Encryption\n"
#                "2.Decryption")
# print(f"Your choice: {choose}")

# result = " "

# if choose==1:
#     for c in plan_text:
#         if c.isupper():
#             result = chr((ord(c)-65+key)%26+65)
#         elif c.isupper():
#             result = chr((ord(c)-97+key)%25+97)
#         else:
#             result+=c 
#     print("Encrypted: ",result)
# elif choose==2:
#     for c in plan_text:
#         if c.isupper():
#             result = chr((ord(c)-65-key)%26+65)
#         elif c.isupper():
#             result = chr((ord(c)-97-key)%25+97)
#         else:
#             result+=c
#     print("Dycrypted: ",result)
# else:
#     print("Please select: 1 or 2...")




