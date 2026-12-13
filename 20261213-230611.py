import math
print ("Enter 1 to convert celcius to farenheit")
print("Enter 2 to convert farenheit to celcius")
print("Enter 3 to find distance between 2 points")
print("Enter 4 to find area of circle")
print("Enter 5 to find circumference of circle")
print("Enter 6 to find simple interest")
choice=int(input("Enter your choice: "))
if choice==1:
    farenheit=int(input("enter farenheit: "))
    celcius=math. ceil((farenheit -32)*5/9)
    print(f"the celcius is:{celcius}")
    

elif choice==2:
    celcius2=int(input("enter celcius: "))
    farenheit2=math. ceil((celcius2*9/5)+32)
    print(f"the farenheit is:{farenheit2}")
    
elif choice==3:
    x2=int(input("enter x2: "))
    x1=int(input("enter x1: "))
    y2=int(input("enter y2: "))
    y1=int(input("enter y1: "))
    distance=math. ceil((math.sqrt(math. pow(x2-x1, 2)+math. pow(y2-y1,2))))
    print(f"the distance between 2 points is: {distance}")
    
elif choice==4:
    radius=int(input("enter radius: "))
    area=math. ceil(math.pi*math. pow(radius, 2))
    print(f"the area of circle:{area}")
    
elif choice==5:
    radius2=int(input("enter radius: "))
    circumference=math. ceil(2*math. pi*radius2)
    print(f"the circumference of circle is:{circumference} ")
    
elif choice==6:
    p=int(input("enter principle: "))
    r=int(input("enter rate: "))
    t=int(input("enter time: "))
    simple_interest=math. ceil(p*r*t/100)
    print(f"the simple interest is:{simple_interest} ")
    
else:
    print("Invalid choice")
        