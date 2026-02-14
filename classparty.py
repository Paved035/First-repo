# Q17. Using Python, write a program named classparty.py that stores party
# contribution data using a dictionary containing dictionaries.Implement a
# function total_contributed(party_items, item_name) that takes the dictionary and
# an item name as input and returns the total quantity of that item contributed by
# all participants.
# Your program should:
# 1. Use dictionaries and lists where necessary.
# 2. Demonstrate how nested dictionaries are used to represent complex data.
# 3. Display the total count of at least three different party items.


# total = []

# party_items = int(input("enter the number of items:"))

# def total_contributed(t2):
#     for i in range(t2):
#         item_name = input(f"enter the item:")
#         quantity = int(input("enter the quantity:"))
#         total.append({"item_name":item_name,"quantity":quantity})
#     print(total)
      
        
# total_contributed(party_items)     



# party_items = {
#     "vikas": {"Pizza": 3, "Soda": 5, "Chips": 2},
#     "charan": {"Pizza": 2, "Cake": 1, "Soda": 3},
#     "Ashmit": {"Chips": 4, "Soda": 2, "Pizza": 1},
#     "Darshan yadav": {"Cake": 2, "Pizza": 1},
#     "pramod":{"pizza":1, "cake":2,"soda":2,"burger":1}
# }


# def total_contributed(party_items, item_name):
#     total = 0
#     for participant, items in party_items.items():
#         total += items.get(item_name, 0)  
#     return total

# # Demonstration
# print("Party Contribution Totals:")
# print(f"Total Pizza: {total_contributed(party_items, 'Pizza')}")
# print(f"Total Soda: {total_contributed(party_items, 'Soda')}")
# print(f"Total Chips: {total_contributed(party_items, 'Chips')}")
# print(f"Total Cake: {total_contributed(party_items, 'Cake')}")
# print(f"Total burger: {total_contributed(party_items, 'burger')}")
 

# party_items = {}

# num = int(input("enter the number of participants:"))
# item = int(input("enter the number of items:"))

# for i in range(1,num+1):
#     for j in range(1,item+1):
#         name  = input("enter the name of the participant:")
#         item_name = input("enter the name of item:")
#         quantity = int(input("enter the quantity:"))
#         party_items["name"] = name[i]
    

# party_items = {}

# while True:
#     name = input("Enter person's name (or type 'done' to finish):")
#     if name.lower() == 'done':
#         break

#     items = {}
#     while True:
#         item = input(f"Enter item brought by {name} (or type 'done' to finish items): ").strip()
#         if item.lower() == 'done':
#             break
#         try:
#             quantity = int(input(f"Enter quantity of {item}: "))
#             items[item] = quantity
#         except ValueError:
#             print("please enter a valid number for the quantity.")
#     party_items[name] = items

# print("\nFinal party_items dictionary:")
# print(party_items)

# n = 1
# birthdays = {"vikas":"18 june","ishaan":"25 november","carol":"19 january","suhas":"12th august"}

# for i in range(n):
#     name = input("enter name(blank to quit):")
#     if name in birthdays:
#         print(birthdays[name] + " is birthday of:" + name)
#     else:
#         print("there is no information of birthday for: " + name)
#         bday = input("enter the birthday of " + name +":")
#         birthdays[name] = bday
#     print(birthdays)


# spam = {"vikas":12,"ravan":13,"pujara":90}
# print(spam.items())


# picnic_items = {"french fries":3,"pizza":2}
# picnic_items.setdefault("sandwich",8)
# print(picnic_items)


# message = "it was a bright cold day in april , clocks were striking thirteen"

# count = {}

# for item in message:
#     count.setdefault(item,0)
#     count[item] += 1

# print(count)
    
# s = ["python"," is"," fun"]
# print("".join(s))


# print("".join(["r","o","c","k"]))


# fruits = [("apple",5),("banana",3),("mango",6)]
# print(sorted(fruits , key = lambda item:item[1]))

# book = "karna is greatest archer of all time and is son of lord sun god"

# wlist = book.lower().split()



# # for word in wlist:
# #     clean = "".join(char for char in word if char.isalpha())
    


# # c.append(wlist)

# # print(c)

# count = {}

# for word in wlist:
#     count.setdefault(word,0)
#     count[word] += 1

# sort_text = sorted(count.items(),key = lambda item:item[1],reverse = True)

# print(sort_text)

# studentslist = []

# numstudents = int(input("enter the number of students:"))

# for i in range(numstudents):
#     name = input("enter the name of the candidate:")
#     marks = float(input("enter the marks scored by candidate:"))
#     studentslist.append({"name":name,"marks":marks})
#     # print(studentslist)

# total = sum(student["marks"] for student in studentslist)
# average = total/len(studentslist)

# topper = max(studentslist , key = lambda student:student["marks"])

# print("topper:",topper)


# bookcontent = "karna is son of lord surya and has defeated lord indra so he is greatest archers of all time in mahabharata"

# wlist = bookcontent.lower().split()

# count = {}

# for word in wlist:
#     count.setdefault(word,0)
#     count[word] += 1

# sort_text = sorted(count.items(),key = lambda item:item[1] , reverse = True)

# print(sort_text)

# top = sort_text[:10]

# print("top 10 words:")

# for word,freq in top:
#     print(f"{word}:{freq}")


# studentslist = []

# numstudents = int(input("enter the number of students:"))

# for i in range(numstudents):
#     name = input(f"enter the name of student{i}:")
#     marks = float(input(f"enter the marks of student{i}:"))
#     studentslist.append({"name":name , "marks":marks})

# topper = max(studentslist , key = lambda student:student["marks"])

# print("topper:",topper)

#print("say hi to vikas\'s mother")

# spam = "hello, world"
# print(spam[0:13])

# name = "vikas"
# age = 18
# print(f"my name is {name} , iam {age} years old")


# name = "      vikas      "
# age = 18

# # print("my name is %s. Iam %s years old."%(name,age))

# # print(",".join(["cats","rats","dogs"]))

# print(name.strip())

# import pyperclip

# pyperclip.copy("arjuna is greatest archers of all time")

# t = pyperclip.paste()

# result = ""

# upper = False

# for ch in t:
#     if upper:
#         result += ch.upper()
#     elif not upper:
#         result += ch.lower()
#     upper = not upper

# pyperclip.copy(result)

# print(result)

# class student:
#     def display(self):
#         print("the student's name is:",self.name)

# s = student()
# s.name = "vikas"

# s.display()
    

# class circle:
#     def area(self):
#         area_of_circle =  3.14*self.radius**2
#         print("area of the circle is:",area_of_circle)
    
# c = circle()
# c.radius = float(input("enter the radius:"))

# c.area()

# class time:
#     def print_time(self):
#         print("original time is:")
#         print(f"{self.hour:02d}:{self.minute:02d}:{self.seconds:02d}")
#     def increment(self,seconds):
#         self.seconds += seconds
#         if self.seconds > 60:
#             self.seconds -= 60
#             self.minute += 1
#         elif self.minute > 60:
#             self.minute -= 60
#             self.hour += 1
#         print("time after increment is:")
#         print(f"{self.hour:02d}:{self.minute:02d}:{self.seconds:02d}")

# t1 = time()
# t1.hour = 3
# t1.minute = 19
# t1.seconds = 32

# t1.print_time()

# t1.increment(60)

# def show(a,b,c):
#     print(f"{a,b,c}")
# show(10,20,c=30)


# class point:
#     def __init__(self,hour,minutes,seconds):
#         self.hour = hour
#         self.minutes = minutes
#         self.seconds = seconds

#     def __str__(self):
#         print("time is:")
#         return f"{self.hour:02d}:{self.minutes:02d}:{self.seconds:02d}"

# p = point(9,45,25)
# print(p)


# class rectangle:
#     def __init__(self,length,breadth):
#         self.length = length
#         self.breadth = breadth
#         self.perimeter = 2*(length + breadth)
#         self.area = length*breadth
#     def __str__(self):
#         return f"the perimeter and area of rectangle is {self.perimeter} and {self.area}"
        

# r = rectangle(5,6)

# print(r)

# class circle:
#     def __init__(self,radius):
#         self.radius = radius
#         self.area = 3.14*radius**2
#     def __str__(self):
#         return f"area of the circle is {self.area}"
   
# c = circle(12)

# print(c)

# class circle:
#     def area(self):
#         area = 3.14*self.r**2
#         print("the area of circle is:",area)

# c = circle()
# c.r = int(input("enter the radius of circle is:"))

# c.area()

# class time:
#     def __init__(self,hour,minutes,seconds):
#         self.hour = hour 
#         self.minutes = minutes
#         self.seconds = seconds
#     def __add__(self,other):
#         new_hour = self.hour + other.hour
#         new_minutes = self.minutes + other.minutes
#         new_seconds = self.seconds + other.seconds
#         if new_seconds > 60:
#             new_seconds -= 60
#             new_minutes += 1
#         elif new_minutes > 60:
#             new_minutes -= 60
#             new_hour += 1
#         print("after adding time is:")
#         return f"{new_hour:02d}:{new_minutes:02d}:{new_seconds:02d}"
    
   
# t1 = time(2,34,56)
# t2 = time(9,17,34)

# print(t1+t2)

# class student:
#     def __init__(self):
#         self.name = input("enter the name:")
#         self.usn = input("enter usn:")
#         self.markslist = []
#         self.totalmarks = 0
#         self.totalpercentage = 0
#     def getmarks(self):
#         print("enter the marks of 3 subjects:")
#         for i in range(1,4):
#             mark = float(input(f"enter the marks of subject {i}:"))
#             self.markslist.append(mark)
#         self.totalmarks += sum(self.markslist)
#         self.totalpercentage += self.totalmarks/3
#     def display(self):
#         print("****student information report****")
#         print("the name of student is:",self.name)
#         print("the usn of the student is:",self.usn)
#         print("the total marks of the student is:",self.totalmarks)
#         print("total percentage by student is:",self.totalpercentage)
#         print("the markslist of the student is:",self.markslist)

# totalmarkslist = []
# studentslist = []

# num = int(input("enter the number of students:"))

# for i in range(1,num+1):
#     print(f"student{i}:")
#     s = student()
#     s.getmarks()
#     s.display()
#     totalmarkslist.append(s.totalmarks)


# print("students list:",totalmarkslist)

# print("cats","dogs","mice",sep="/")

# import random

# spam = ["elephant","lion","tiger","dogs","bat"]

# random.shuffle(spam)

# print(random.choice(spam))

# print(spam[:-1])

# for i in range(1,6):
#     print(i, end=" ")
# del spam[3]
# print(spam)


# spam.sort()

# print(spam)

# c = float(input("enter value of c:"))
# d = float(input("enter value of d:"))

# def product(a,b):
#     return a*b

# print("product of 2 numbers:",product(c,d))

# eggs = "global"

# def spam():
#     print(eggs)

# def bacon():
#     eggs = "bacon local"
#     print(eggs)
#     spam()

# bacon()
# print(eggs)


# a = float(input("enter the value of a:"))
# b = float(input("enter value of b:"))

# def divexp(a,b):
#     try:
#         assert a > 0 ,"a must be positive number"
#         if b == 0:
#             raise ZeroDivisionError("division by zero is not allowed")
#         c = a/b
#         print("result:",c)
#     except ZeroDivisionError as Ze:
#         print("error:",Ze)
#     except AssertionError as Ae:
#         print("error:",Ae)

# divexp(a,b)

# class point:
#     x = 10
#     y = 20

# blank = point()
# print(f"{blank.x},{blank.y}")


# class circle:
#     pass

# c = circle()
# c.pi = 3.14
# c.r = float(input("enter the radius of circle:"))

# def area(t):
#     area_of_circle = t.pi*t.r**2
#     print("area of circle is:",area_of_circle)

# area(c)

# class Address:
#     pass
# class student:
#     pass

# address = Address()
# address.city = input("enter the city the student lives in:")
# address.pincode = int(input("enter pin code:"))

# address.student = student()
# address.student.name = input("enter name of the student:")
# address.student.age = int(input("enter age:"))

# def details(t):
#     print("name of student:",t.student.name)
#     print("age:",t.student.age)
#     print("city:",t.city)
#     print("pin code:",t.pincode)

# details(address)

# class point:
#     pass
# class rectangle:
#     pass

# box = rectangle()
# box.width = 100
# box.height = 200

# box.corner = point()
# box.corner.x = 0
# box.corner.y = 0

# def find_center(p):
#     p.x = p.corner.x + p.height/2
#     p.y = p.corner.y + p.width/2
#     print(f"center is:({p.x},{p.y})")

# find_center(box)

# import copy

# class point:
#     pass

# p = point()
# p.x = 6
# p.y = 7 

# p1 = copy.copy(p)

# print(p1 is p)
# print(p1.x == p.x)

for i in range(1,10):
    if i == 5:
        continue
    print(i)
   