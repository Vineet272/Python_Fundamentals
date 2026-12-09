#it is a special method which automatically executes when an object is created, just like constructors in c++
#main purpose is to initialize the attributes of objects, it is also called DUNDER method

class Person:
    # def __init__(self):
    #     print("Person oject created")

    def __init__(self,name,age):
        self.name = name
        self.age = age

# p1 = Person()   #we are not calling __init__ it will automatically called
p2 = Person("vineet", 23)   #this is one more usecase we want every object to created with certain attributes
p3 = Person("Rahul", 22)  #we can do this by creating normal method as well  but then we need to call it manually, only for initialization we use __init__()
print(p2.name)
print(p3.name)
