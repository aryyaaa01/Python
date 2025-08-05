# class Employee:
#     id=12
#     name="arya"
#     def display(self):
#         print("ID:%d\nName:%s"%(self.id,self.name))
# emp=Employee()
# del emp.id
# del emp.name
# emp.display()


# class car:
#   def __init__(self,modelname,year):
#         self.modelname=modelname
#         self.year=year  
#   def display(self):
#      print(self.modelname,self.year)
# c1=car("Toyota",2016)
# c1.display()


# class Employee:
#     def __init__(self,name,id):
#         self.id=id
#         self.name=name
#     def display(self):
#        print("ID:%d\nName:%s"%(self.id,self.name))
# emp1=Employee("john",101)
# emp2=Employee("david",65)
# emp1.display()
# emp2.display()



# class Student:
#     def __init__(self):
#         print("This is non parametrized constructor")
#     def show(self,name):
#         print("Hello",name)
# student=Student()
# student.show("john")



# class Student:
#     def __init__(self,name,id,age):
#         self.name=name
#         self.id=id
#         self.age=age
# s=Student("John",101,22)
# print(getattr(s,'name'))
# setattr(s,"age",23)
# print(getattr(s,'age'))
# print(hasattr(s,'id'))
# delattr(s,'age')


# #single inheritance#
# class Animal:
#     def speak(self):
#         print("Animal Speaking")
# class Dog(Animal):
#     def bark(self):
#         print("dog barking")
# d=Dog()
# d.bark()
# d.speak()



# #Multi level inheritance#
# class Animal:
#     def speak(self):
#         print("Animal Speaking")
# class Dog(Animal):
#     def bark(self):
#         print("dog barking")
# class DogChild(Dog):
#     def eat(self):
#         print("Eating bread..")
# d=DogChild()
# d.bark()
# d.speak()
# d.eat()



## MULTIPLE INHERITANCE#
# class Calculation1:
#     def Summation(self,a,b):
#         return a+b
# class Calculation2:
#     def Multiplication(self,a,b):
#         return a*b
# class Derived(Calculation1,Calculation2):
#     def Divide(self,a,b):
#         return a/b
# d=Derived()
# print(d.Summation(10,20))
# print(d.Multiplication(2,34))
# print(d.Divide(30,3))



     # #Hierarchical Inheritance#
# class Parent:
#     def func1(self):
#         print("This function is in parent class.")
# class Child1:
#     def func2(self):
#         print("This function is in child 1.")
# class Child2(Parent):
#     def func3(self):
#             print("This function is in child 2.")
# a=Child1()
# b=Child2()
# a.func1()
# a.func2()
# b.func1()
# b.func3()



       ##POLYMORPHISM#
# class Bank:
#      def getroi(self):
#           return 10
# class SBI(Bank):
#      def getroi(self):
#           return 7
# class ICICI(Bank):
#      def getroi(self):
#           return 8
# b1=Bank()
# b2=SBI()
# b3=ICICI()
# print("Bank rate of interest:",b1.getroi())
# print("SBI rate of interest:",b2.getroi())
# print("ICICI rate of interest:",b3.getroi())




# class Bird:
#     def intro(self):
#         print("There are many types of birds.")
#     def flight(self):
#         print("Most of the birds can fly but some cannot.")
# class sparrow(Bird):
#     def flight(self):
#         print("Sparrows can fly.")
# class ostrich(Bird):
#     def flight(self):
#         print("Sparrows can fly.")
# obj_bird = Bird()
# obj_spr = sparrow()
# obj_ost = ostrich()
# obj_bird.intro()
# obj_bird.flight()
# obj_spr.intro()
# obj_spr.flight()
# obj_ost.intro()
# obj_ost.flight()



# #HYBRID INHERITANCE#
# class A:
#     def calling(self):
#         print("Heyyy")
# class B(A):
#     def talking(self):
#         print("Hellooo")
# class C(A):
#     def speaking(self):
#         print("Haiii")
# class D(B,C):
#     def asking(self):
#         print("How are youuu")
# o=D()
# o.calling()
# o.talking()
# o.speaking()
# o.asking()



      # ENCAPSULATION#
##PROTECTED MEMBERS#
# class Base: 
# 	def __init__(self): 
# 		self._a = 2
# class Derived(Base): 
# 	def __init__(self): 
# 		Base.__init__(self) 
# 		print("Calling protected member of base class: ", self._a) 
# 		self._a = 3
# 		print("Calling modified protected member outside class: ", self._a) 
# obj1 = Derived() 
# obj2 = Base() 
# print("Accessing protected member of obj1: ", obj1._a) 
# print("Accessing protected member of obj2: ", obj2._a) 



# #PRIVATE MEMBERS#
# class Base:
#     def __init__(self):
#         self.a="Hello"
#         self.__c="world"
# class Derived(Base):
#     def __init__(self):
#         Base.__init__(self)
#         print("Calling private number of base case:")
#         print(self.__c)
# obj1=Base()
# print(obj1.a)


##DATA ABSTRACTION##
# from abc import ABC,abstractmethod
# class Animal(ABC):
#     @abstractmethod
#     def make_sound(self):
#         pass
# class Dog(Animal):
#     def make_sound(self):
#         return "Woof!"
# class Cat(Animal):
#     def make_sound(self):
#         return "Meoww!"
# dog=Dog()
# cat=Cat()
# print(dog.make_sound())
# print(cat.make_sound())



