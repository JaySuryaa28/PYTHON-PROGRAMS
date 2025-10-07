a=int(input("enter a numbe"))
print(a)
if(a%4==0 and a%100!=0):
   print("that is leap year")
elif(a%400==0)and(a%100==0):
   print("that is  leap year")
else:
    print("not a leap year")

