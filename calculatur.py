print("What number do you want")
number_1 = input()
number_1 = int(number_1)

number_2 = input()
number_2 = int(number_2)

print("What do you want to do?")




def multiplication(x,y):
    return x * y

def addition(x,y):
    return x + y

def subtracion(x,y):
    return x - y 

def division(x,y):
    return x / y 

print("1. addition")
print("2. subtracion")
print("3. division")
print("4. multiplication")

choice = input()

if choice == "1":
   answer = addition (number_1, number_2)
   print(answer)

if choice == "2":
  answer = subtracion (number_1, number_2)
  print(answer)

if choice == "3":
  answer = division (number_1, number_2)
  print(answer)

if choice == "4":
   answer = multiplication (number_1, number_2)
   print(answer)


