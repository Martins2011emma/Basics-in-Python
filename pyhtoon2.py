age = int(input("Enter a number: "))
if age >= 18:
    print("You are an adult👨👩.")
else:
        print("You are not an adult.")
        
n = int(input("Enter a number: "))
rem = n % 5
if rem == 0:
     print(n,"is divisible by five")
else:
    print(n,"is not divisible by five")
    
value = int(input("Enter a number: "))
if value < 0:
    print("Value is negative.")
else:
    print("Value is positive.")
    
cp = int(input("Enter cost price: "))
sp = int(input("Enter selling price: "))
if cp < sp:
    print("Your trade was a profit.")
else:
    print("Your trade was a loss.")
    
no = int(input("Enter a number: "))
if no < 15:
    print(no,"is less than 15.")
else:
    print(no,"is greater than 15.")
    
num = int(input("Enter a number: "))
rem = num % 2
if rem == 0:
    print(num,"is even.")
else:
    print(num,"is odd.")