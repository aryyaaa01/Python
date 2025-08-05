# c=lambda a,b:a+b
# print(type(c))
# print(c(a=10,b=20))




# map
# numbers=[30,22,44,12]
# def fun(num):
#     return num*2
# print(list(map(fun,numbers)))




#using lambda
# numbers=[30,22,44,12]
# print(list(map(lambda x:x*2,numbers)))



##filter
# numbers=[12,34,36,9,10]
# def is_even(num):
#     if num%2==0:
#         return True
#     else:
#         return False
# print(list(filter(is_even,numbers)))





# numbers=[12,34,36,9,10]
# def is_even(num):

#     print(list(filter(lambda num:True if num%2==0 else False,(is_even,numbers))))





# from functools import reduce
# s=reduce(lambda a,b:a*b,range(1,6))
# print(s)


# #square#
# square=lambda x:x*x
# print(square(5))


#odd or even#
# odd_even=lambda x:"even" if x%2==0 else "odd"
# print(odd_even(3))


# #maximum of 2 numbers#
# maximum=lambda a,b:a if a>b else b 
# print(maximum(10,8))


# #string start with "A"#
# string =lambda s:s.startswith('A')
# print(string("Arya"))






