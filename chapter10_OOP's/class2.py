#methods in python class and the use of "self" parameter
class Student:
    name = "Vineet"
    age = 18
    stream = "PCM"
 
#this will not work beacuse when we call that function it actually passes as s1.greet(s1) with object as its argument
#to resolve this we use self paramter with this function definition which is a reference to that object
    def greet(self):
        print(f"Namaste🙏 from {self.name} of stream {self.stream}")
    # def greet(kk):
    #         print(f"Namaste🙏 from {kk.name} of stream {kk.stream}")
    #self just a naming convention we can use any word

#same thing will happen with these simple print also s1.hello(s1) but it is not accepting any argument so error occured like upper function
#again either we "self" or mark it as staticmethod
    @staticmethod
    def hello():
        print("Hello World")

s1 = Student()
s1.greet()      #s1.greet(s1)  same thing
s1.hello()