# name = input("enter your name : ")
# print(f"good afternoon {name}!")

# t = (7,0,8,0,0,9)
# print(t.count(0))

# s = {1,'1'}
# print(s,type(s))
# s = set()
# s.add(1)
# s.add('1')
# print(s)

# dict = {}
# name = input("enter friend name : ")
# lang = input("enter language name : ")
# dict.update({name : lang})
# name = input("enter friend name : ")
# lang = input("enter language name : ")
# dict.update({name : lang})
# name = input("enter friend name : ")
# lang = input("enter language name : ")
# dict.update({name : lang})
# name = input("enter friend name : ")
# lang = input("enter language name : ")
# dict.update({name : lang})
# print(dict)

# a = int(input("enter number : "))
# b = int(input("enter number : "))
# c = int(input("enter number : "))
# d = int(input("enter number : "))
# if(a>b and a>c and a>d): print(f"a which is {a} is greatest")
# elif(b>a and b>c and b>d): print(f"b which is {b} is greatest")
# elif(c>a and c>b and c>d): print(f"c which is {c} is greatest")
# else: print(f"d which is {d} is greatest")

# a = int(input("enter marks : "))
# b = int(input("enter marks : "))
# c = int(input("enter marks : "))
# if(a>33 and b>33 and c>33 and (a+b+c)>120): 
#     print("passed")
# else: print("failed")

# list = [1,2,3,4,5.6]
# for i in range (0,len(list)):
#     print(list[i],i)

# while(i<len(list)):
#     print(list[i])
#     i+=1

# number = int(input("enter number jiska table chahiye"))
# for i in range (1,11):
#     print(f"{number}*{i}={number*i}")

# l = ["harry","soham","sachin","rahul"]
# for i in range(0,3):
#     if(l[i].startswith('s')):
#         print(f"hello {l[i]}")

# n = int(input("enter a number : "))
# for i in range(2,n):
#     if(n%i == 0):
#         print("not a prime number")
#         break
# else:
#     print("number is prime")

# n = int(input("enter a number : "))
# i = 2
# sum = 1
# while(i<=n):
#     sum *= i
#     i+=1
# print(sum)

# for i in range(1,3):
#     for j in range(1,2*i-1):
#         print('*')

# def max(a,b,c):
#     if(a>b and a>c): return a
#     elif(b>a and b>c): return b
#     else: return c

# a = int(input("enter first number : "))
# b = int(input("enter second number : "))
# c = int(input("enter third number : "))
# maximum  = max(a,b,c)
# print(f"{maximum} is the greatest number")

# celcius = int(input("enter the temperature : "))
# def farh(celcius):
#     return celcius*(9/5) + 32

# farheniet = farh(celcius)
# print(farheniet)

def pattern(n):
    if(n==0): return
    # for i in range (0,n): print("X",end="")
    # print("")
    print("*"*n)
    pattern(n-1)
n = int(input("enter a number : "))
pattern(n)