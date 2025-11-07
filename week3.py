#odd and even 

# num=int(input("enter a number "))
# if num%2==0:
#     print("even")
# else:
#     print("odd")


#To find the difference between a given number and 17. If the number is greater than 17, return double the 
# absolute difference.


# def difference(n):
#   if n>17:
#     return 2*abs(n-17)
#   else:
#     return abs(n-17)    
# num=int(input("enter a number"))
# print("result is ",difference(num))


# def difference(n):
#     if n > 17:                
#         return 2 * abs(n - 17) 
#     else:
#         return abs(n - 17)

# num = int(input("Enter a number: "))
# print("Result is", difference(num))



#3.3


# def near_thousand(n):
#     if (900 <= n <= 1100) or (1900 <= n <= 2100):
#         return True
#     else:
#         return False

# num = int(input("Enter a number: "))
# print("Result is", near_thousand(num))


#3.4

# a=int(input("enter first number"))
# b=int(input("enter second number "))
# c=int(input("enter third number "))
# if a==b==c:
#     print(3*(a+b+c))
# else:
#     print("result",a+b+c)


#3.5
# a=int(input("enter a number"))
# fact=1
# if num<0:
#     print("fctorial not exist ")
# else:
#     for i in range(1,a+1):
#         fact=fact*i
#     print("factorial is ",fact)

# a=int(input("enter a number "))
# b=int(input("enter another number "))
# c=int(input("enter one more number "))
# d=(b**2)-(4*a*c)
# print("maximum is ",max(a,b,c))



year=int(input("enter a year"))
if(year%4==0 and year %100!=0)or(year%400==0):
    print("leap year ")
else:
    print("not a leap year")