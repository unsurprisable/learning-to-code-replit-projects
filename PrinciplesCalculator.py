def Add(num1, num2):
  return num1 + num2

def Subtract(num1, num2):
  return num1 - num2

def Multiply(num1, num2):
  return num1 * num2

def Divide(num1, num2):
  return num1 / num2




num1 = float(input("First number: "))
num2 = float(input("Second number: "))


operation = 0


while operation < 1 or operation > 4:
  print("\nChoices: ")
  print("1. Add")
  print("2. Subtract")
  print("3. Multiply")
  print("4. Divide\n")

  operation = float(input("Pick a # choice: "))


  if operation == 1:
    answer = Add(num1, num2)
  elif operation == 2:
    answer = Subtract(num1, num2)
  elif operation == 3:
    answer = Multiply(num1, num2)
  elif operation == 4:
    answer = Divide(num1, num2)
  else:
    print("\nPlease input a number 1-4")
    

print(f"Your answer is: {answer}")
