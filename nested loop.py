
# n=5
# count=0
# for i in range(0,n):
#     for j in range(0,n):
#         count+=1
#         print( count ,end=" ")
#     print()





# n=5
# for i in range(0,n):
#     for j in range(0,n):
#         print("* ",end=" ")
#     print()



# Inverted right half pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,n-i):
#         print( "* ",end=" ")
#     print()

    
#Right half pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("* ",end=" ")
#     print()



# Left half pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,n-i):
#         print(" ",end=" ")
    

#     for k in range(0,i+1):
#         print("*",end=" ")
#     print()




# Floyd's triangle
# n=5
# count=0
# for i in range(0,n):
#     for j in range(0,i+1):
#         count+=1
#         print( count ,end=" ")
#     print()



# Inverted left half pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print(" ",end=" ")

#     for k in range(0,n-i):
#         print("*",end=" ")
#     print()


# Full pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,n-i):
#         print("",end=" ")
#     for k in range(0,i+1):
#         print("* ",end="")
#     print()




# Inverted pyramid
# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("",end=" ")
#     for k in range(0,n-i):
#         print("* ",end="")
#     print()




# Diamond pattern
# n=5
# for i in range(0,n-1):
#     for j in range(0,n-i):
#         print("",end=" ")
#     for k in range(0,i+1):
#         print("* ",end="")
#     print()
# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("",end=" ")
#     for k in range(0,n-i):
#         print("* ",end="")
#     print()



# Hourglass pattern

# n=5
# for i in range(0,n):
#     for j in range(0,i+1):
#         print("",end=" ")
#     for k in range(0,n-i):
#         print("* ",end="")
#     print()
# n=5
# for i in range(1,n):
#     for j in range(0,n-i):
#         print("",end=" ")
#     for k in range(0,i+1):
#         print("* ",end="")
#     print()



# Hollow square

# n=5
# for i in range(0,n):
#     for j in range(0,n):
#         if(i==0 or i==n-1 or j==0 or j==n-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()






# Hollow pyramid#

# n=5
# for i in range(0,n):
#     for j in range(0,n-i):
#         print(" ", end="")

#     for k in range(0,i+1):
#         if i==0 or i==n-1 or k==0 or k==i:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()


#Hollow inverted pyramid#

# n=5
# for i in range(0,n):
#     for j in range(0, i+1):
#         print(" ", end="")

#     for k in range(0, n-i):
#         if i==0 or k==0 or k==n-i-1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()





#Hollow diamond#

# n = 5
# for i in range(0, n):
#     for j in range(0,n-i):
#         print(" ", end="")

#     for k in range(0,i+1):
#         if i==0 or k==0 or k==i:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# for i in range(1,n):
#     for j in range(0,i+1):
#         print(" ",end="")

#     for k in range(0,n-i):
#         if k==0 or k==n-i-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()




#calculator#

# choice=0
# res=0
# while True:
#     print("1 . ADDITION")
#     print("2 . SUBTRACTION")
#     print("3 . MULTIPLICATION")
#     print("4 . DIVISION")
#     print("5 . EXIT")
#     choice=int(input("Enter your choice: "))
#     if choice==1: 
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print(a+b)
#     elif choice==2:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print(a-b)
#     elif choice==3:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         print(a*b)
#     elif choice==4:
#         a=int(input("Enter the first number:"))
#         b=int(input("Enter the second number:"))
#         if b!=0:
#             print(a/b)
#         else:
#             print("not divissible")
#     elif choice==5:
#         break



# while True:
#     print("1 .Registration")
#     print("2 .Login")
#     print("3 .EXIT")
#     choice=int(input("Enter your choice:"))
#     if choice==1:
#         name=(input("NAME:"))
#         address=(input("ADDRESS:"))
#         username=(input("USERNAME:"))
#         password=(input("PASSWORD:"))
#         age=int(input("AGE:"))
#         phonenumber=input("PHONE NUMBER")
#         if age<18:
#             print("you can't register ")
#             continue
#         print("Registered successfully")
#     elif choice==2:
#         age=int(input("AGE:"))
#         if age<18:
#             print("You can't login.Age must be 18 or above")
#             continue
#         username=(input("USERNAME:"))
#         password=(input("PASSWORD:"))
#         print("Login successfully")
#     elif choice==3:
#         break




# while True:
#     print("1 .Registration")
#     print("2 .Login")
#     print("3 .EXIT")
#     choice=int(input("Enter your choice:"))
#     if choice==1:
#         name=(input("NAME:"))
#         address=(input("ADDRESS:"))
#         username=(input("USERNAME:"))
#         password=(input("PASSWORD:"))
#         age=int(input("AGE:"))
#         phonenumber=input("PHONE NUMBER")
#     elif choice==2:
#         username=(input("USERNAME:"))
#         password=(input("PASSWORD:"))
#         age=18
#         if username==username and password==password and age>=18 and len(phonenumber)==10:
#          print("Login successfully\n")
#         else:
#            print("invalid")
#     elif choice==3:
#         break





#A#

# n = 7
# for i in range(0,n):
#     for j in range(0,n-i):
#         print(" ", end="")

#     for k in range(0,i+1):
#         if i==3 or k==i or k==0:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()



# n=6
# for i in range(1,n):
#     for j in range(1,i+1):
#         print( j ,end=" ")
#     print()



# for i in range(1,6):
#     num=i
#     for st in