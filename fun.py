# def is_even(num):
#  if num%2==0:
#       print(num,"is even")
#  else:
#       print(num,"is odd")

# a=int(input("Enter the number:"))
# is_even(a)




# def fact(n):
#     fact=1
#     for k in range(1,num+1):
#         fact=fact*k
#     print(fact)

# num=int(input("Enter the number:"))
# fact(num)





# #factorial
# def fact(n):
#     fact=1
#     for k in range(1,num+1):
#         fact=fact*k
#     return fact

# num=int(input("Enter the number:"))
# f=fact(num)
# print(f"fact of {num} is {f}")





# #leap year
# def leap(yr):
#     yr=int(yr)
#     if( yr%4==0 and yr%100!=0) or (yr%400==0):
#         print("This year is leap year ")
#     else:
#         print("This year is not leap year")

# yr=int(input("Enter the year:"))
# leap(yr)



# def Display(name,age):
#     print(f"My name is {name} and I am {age} year's old")
# Display(name="arya",age=20)




# def Display(**a):
#     print(f"Hi {a['name']} Welcome to {a['course']} course")

# Display(name="arya",course="python")





# def ADDITION(x,y):
#     ans=x+y
#     print(ans)
# def SUBTRACTION(x,y):
#     ans=x-y
#     print(ans)
# def MULTIPLICATION(x,y):
#     ans=x*y
#     print(ans)
# def DIVISION(x,y):
#     ans=a/b
#     print(ans)
# choice=0
# res=0
# while True:
#     a=int(input("Enter the first number:"))
#     b=int(input("Enter the second number:"))
#     print("1 . ADDITION")
#     print("2 . SUBTRACTION")
#     print("3 . MULTIPLICATION")
#     print("4 . DIVISION")
#     choice=int(input("Enter your choice: "))
#     if choice==1: 
#         ADDITION(a,b)
#     elif choice==2:
#         SUBTRACTION(a,b)
#     elif choice==3:
#         MULTIPLICATION(a,b)
#     elif choice==4:
#             DIVISION(a,b)
#     else:
#         print("Plaease enter a valid. input from choices given")
#         break






##global
#a=10
#def fun():
#   global a
#    a+=3
#   print(a)

#fun()

#def sub():
#    global a
#    a-=2
#    print(a)
#sub()




# factorial
# def fact(num):
#     if num==1:
#         return num
#     else:
#         return num*fact(num-1)
# print(fact(5))





# def fun():
#     print("helloo")
#     fun()
# fun()




## fibonacci
# first,second=0,1
# print(first,second,end=" ")
# for j in range(8):
#     third=first+second
#     print(third,end=" ")
#     first,second=second,third



# for i in range(5):
#     n=65
#     for j in range(i+1):
#         print(chr(n),end=" ")
#         n+=1
#     print("")




# for i in range(1,6):
#     num=i
#     for j in range(1,i+1):
#         print(num,end=" ")
#         num+=i
#     print(" ")



# def palindrome(num):
#     temp=num
#     rev=0
#     while num>0:
#         digit=num%10
#         rev=rev*10+digit
#         num=num//10
#     if temp==rev:
#         print("The number is palindrome")
#     else:
#         print("The number is not palindrome")
# palindrome(101)




# #return the maximum from a list#
# def max_(list):
#     return max(list)
# print(max_([3,4,67,88,90]))




# #reverse of a string#
# def rev(s):
#     if s=="":
#         return s
#     else:
#         return rev(s[1:])+s[0]
# print(rev("arya"))



# #check vowels in a string#
# def string(s):
#     count=0
#     vowels="AEIOUaeiou"

#     for i in s:
#         if i in vowels:
#             count=count+1
#     return count
# print(string("aeiou"))



# #even number from a list#
# def even(list):
#     return[x for x in list if x%2==0]
# print(even([10,33,13,16,17]))


# #power#
# def power(a,b):
#     num=1
#     for i in range(b):
#         num=num*a
#     return num
# print(power(2,4))

