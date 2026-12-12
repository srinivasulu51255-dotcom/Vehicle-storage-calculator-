
print("********************************")
print("VEHICLE SERVICE CENTER")
print("VEHICLE STORAGE CHARGE CALCULATOR")

print("********************************")

Name = input('Enter customer name :')
vehicle_number = input("Enter a vehicle number :")

print("select vehicle type")
print("1.car")
print("2.Bike")
print("3.Auto")
print("4.truck")

choice =int(input("choice your number:"))

if choice == 1:
    vehicle ="car"
    rate = 100
elif choice==2:
    vehicle ="Bike"
    rate=50
elif choice==3:
    vehicle="Auto"
    rate=150
elif choice==4:
    vehicle="truck"
    rate=200
else:
    print("invalid vehicle choice")
    exit()

Days=int(input("Enter a no.of days:"))

if Days <=0:
    print("invalid no.of days")
    exit()

total = Days * rate

print("************Customer Bill************")
print(f"CUSTOMER NAME :{Name}")
print(f"VEHICLE NUMBER :{vehicle_number}")
print(f"VEHICLE TYPE :{vehicle}")
print(f"Storage Da ys :{Days}")
print(f"Daily Charge :{rate}")
print("-------------------------------")
print("Total Amount  :Rs.",total)
print("==============================")
print("Thank you for visiting!..")
