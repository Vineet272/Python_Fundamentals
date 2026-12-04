#it is a special method which automatically executes when an object is created, just like constructors in c++
#main purpose is to initialize the attributes of objects, it is also called DUNDER method

class Person:
    def __init__(self):
        print("Person oject created")

p1 = Person()   #we are not calling __init__ it will automatically called

