##leap year##
# year=2004
# if( year%4==0 and year%100!=0) or (year%400==0):
#     print("this is a leap year.")
# else:
#     print("it's not a leap year.")


##print no. from 1 to 5#
# count=1
# while count<5:
#     print(count)
#     count+=1

##even no.##
# count=1
# while count<=10:
#     if count%2==0:
#         print(count)
#     count+=1

##sum of digits##
# number=int(input("Enter the number:"))
# sum=0
# while number>0:
#     digit=number%10
#     sum+=digit
#     number=number//10
# print("Sum of digits:",sum)


##pallindrome##
# num=int(input("enter the number:"))
# temp=num
# rev=0
# while num>0:
#     digit=num%10
#     rev=rev*10+digit
#     num=num//10
# if temp==rev:
#     print("The number is pallindrome.")
# else:
#     print("The number is not palindrome.")


##count the number of digits##
# num=int(input("Enter a number:"))
# count=0
# if num==0:
#     count=1
# else:
#     while num>0:
#         num=num//10
#         count+=1
# print("Number of digits:",count)



##factorial##
# num=int(input("Enter the no:"))
# fact=1
# for k in range(1,num+1):
#     fact=fact*k
# print("this is the factorial of the num:",fact)


