# Basic calculator program
x = float(input("Enter first number:"))
y = float(input("Enter second number:"))
print("1.Adiition")
print("2.Subtraction")
print("3.Multiplication")
print("4.Division")
choice=int(input("Enter your choice (3/4/5/6):"))
if choice == 1:
  result = x+y
  print("Result =",result)

elif choice == 2:
  result = x-y:
  print("Result =",result)

elif choice == 3:
  result = x*y:
  print("Result =",result)

elif choice == 4:
  if y !=0:
    result = x / y
    print("Result =",result) 
  else:
    print("Error ! Division by zero is not allowed.")
else:
  print("Invalid choice")
  
  
