# set={1,2,3,4,'ac'}
# print(type(set))

#using set() method
# Days=set(["Monday","Tuesday","Wednesday","Thursday"])
# print(Days)
# print(type(Days))
# for i in Days:
#     print(i)


#using add method
# Months=set(["January","February","March","April","May","June"])
# print(Months)
# Months.add("July")
# print(Months)


#using update() function
# Months=set(["January","February","March","April","May","June"])
# print(Months)
# Months.update(["July","August"]);
# print(Months)


#using discard() method
# Months=set(["January","February","March"])
# print(Months)
# Months.discard("January")
# print(Months)

#using remove() function
# Months=set(["January","February","March","April"])
# print(Months)
# Months.remove("January")
# print(Months)

#union
# Days1={"Monday","Tuesday","Wednesday","Thursday"}
# Days2={"Friday","Saturday","Sunday"}
# print(Days1|Days2)

#intersection
# Days1={"Monday","Tuesday","Wednesday","Thursday"}
# Days2={"Friday","Saturday","Sunday","Monday","Tuesday"}
# print(Days1&Days2)

#comparison
# Days1={"Monday","Tuesday","Wednesday","Thursday"}
# Days2={"Monday","Tuesday"}
# Days2={"Friday","Monday","Tuesday"}
# print(Days1>Days2)
# print(Days1<Days2)
# print(Days1==Days2)


# list=["january","february","march","april"]
# a=set(list)
# print(a)


# b=set()
# for i in range(5):
#     a=int(input("Enter the number:"))
#     b.add(a)
# print(b)


# sentence=input("Enter a sentence:")
# found_vowels=set("aeiou")& set (sentence.lower())
# print(found_vowels)

# vowels=set()
# a=input("Enter a sentence:")
# for i in a.lower():
#     if i in 'aeiou':
#         vowels.add(i)
# print(vowels)


