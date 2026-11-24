#creating a simple class with attributes
class Employee:
    name = "Vineet"
    age = 24
    profession = "data analyst"

#object instantiation of the class
vineet = Employee()
# print(f"{vineet.name}\n{vineet.age}\n{vineet.profession}\n")

#Class Atrributes VS Object Attributes
print(vineet.name)    #class attribute 
salary = vineet.sal = 100000 #this is object/instance attribute belonging to this object only
print(salary)
#note : object attributres have higher preference than object attributes
vineet.profession = "SDE"  #for this object the profession value is updated to SDE via instance attribute method
print(vineet.profession)

obj = Employee()
print(obj.profession) #it will print the class attribute value only