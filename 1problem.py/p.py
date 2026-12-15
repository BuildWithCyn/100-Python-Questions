# Q.1- User will input (3ages).Find the oldest one

age1 =int(input("Enter first age :"))
age2 =int(input("Enter secound age :"))
age3 =int(input("Enter third age :"))

if age1 > age2 and age1 > age3:
        print("age1 is oldest",age1)
        
elif age2 > age3  and age2 > age1:

        print("age2 is oldest:",age2)
else:{
        print("age3 is oldest",age3)
    }