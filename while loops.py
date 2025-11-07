#1 basic while loop
x = 0
while x<5:
    print(x)
    x+=1


#2 using while with a break condition
x = 0
while True: #infinite loop
    print(x)
    x+=1
    if x==5:
        break #exit the loop


#3 using while with a continue statement
x = 0 
while x<5:
    x+=1
    if x == 3:
        continue #skip the rest of the loop when x is 3
print(x)


#4 using while with a compound condition
x,y = 0,10
while x<5 and y>5:
      print(f"x={x}, y={y}")
      x+=1
      y-=1


#5 using while with else
x=0
while x<3:
    print(x)
    x+=1
else:
    print("Loop finished!")


#6 infinite while loop
while True:
    print("This will run forever unless broken.")
    break #prevent infinite loop


#7 using while with user input
password = ""
while password != "1234":
    password = input("Enter the password: ")
    if password == "1234":
        print("Access granted!")
    else:
        print("Inccorrect password, try again")


#8 using while to process a list
numbers = [1,2,3,4,5]
while numbers:
    print(numbers.pop()) #removes the prints the last element


#9 using while with a counter
counter = 10
while counter > 0:
    print(f"Countdown: {counter}")
    counter-=1


#10 nested while loops
x=0
while x<3:
    y=0
    while y<3:
        print(f"x={x}, y={y}")
        y+=1
    x+=1


#11 using while with a timer
import time
countdown=5
while countdown > 0:
    print(f"Countdown: {countdown}")
    time.sleep(1) #pause for 1 second
    countdown -=1


#12 using while with boolean flags
flag = True
x=0
while flag:
    print(x)
    x+=1
    if x == 5:
        flag = False


#13 using while to validate user input
age = -1
while age < 0:
    try:
      age = int(input("Enter your age: "))
      if age < 0:
          print("Age cannot be negative!")
    except ValueError:
        print("Please enter a valid number.")


#14 using while to iterate over a file
with open("exmaple.txt", "r") as file:
    line = file.readline()
    while line:
        print(line.strip())
        line = file.readline()


#15 simulating a do-while loop
while True:
    number = int(input("Enter a number greater than 0"))
    if number > 0:
        break
print(f"You have entered: {number}")


#16 using while with logical negation
x=0
while not (x>5): #loop until x is greater than 5
    print(x)
    x+=1


#17 using while with exception handling
while True:
    try:
        number = int(input("Enter a number: "))
        print(f"You have entered: {number}")
        break
    except ValueError:
        print("Invalid input. Please try again.")


#18 using while with iterators
my_iter = iter(1,2,3,4)
while True:
    try:
        print(next(my_iter))
    except StopIteration:
        break


#19 using while to implement a menu system
while True:
    print("Menu.")
    print("1. Option 1")
    print("2. Option 2")
    print("3. Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        print("You chose Option 1.")
    elif choice == "2":
        print("You chose Option 2.")
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")


#20 using while for Fibonacci Sequence
a,b = 0,1
while b<100:
    print(b)
    a,b = b,a+b
