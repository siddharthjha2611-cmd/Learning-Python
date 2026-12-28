# name = "siddharth" 

# #slicing strings
# shortname = name[2:6]   #0 se 6-1=5th index tk value le lega ye
# print(shortname)

# #slicing strings with skipping
# number = "123456789"
# num = number[3:8:2]   #ye jo 2 likha h ye actual m 2-1=1 mtlb ek ek index skip krega slicing k baad
# print(num)
# city = "greater noida"
# small_city = city[1:11:4]   #isme 3 index skip krega boss
# print(small_city)

#strings functions
# name = "siddharth"
# a = len(name) #1
# print(a)
# b = name.endswith("orth") #2
# print(type(b))
# print(b)
# c = name.startswith('s') #3
# print(c)
# d = name.capitalize() #4 capitalize the first letter only in the whole string
# print(d)

#escape sequence characters
print("C:\\Python\\Scripts") #\ ek hi lgaoge to error ayega
#Agar tu chahta hai ki Python escape sequences ko process na kare, toh r use kar sakta hai.
print(r"Hello\nWorld")