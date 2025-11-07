#1 basic iteration over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)


#2 iterating over a range
for i in range(5): #0 to 4
    print(i)


#3 iterating with a custom step in range
for i in range(0, 10, 2): #0,2,4,6,8
    print(i)


#4 iterating over a string
for char in "hello":
    print(char)


#5 iterating over a dictionary
#keys only:
my_dict = {"a": 1, "b": 2, "c": 3}
for key in my_dict:
    print(key)
#keys and values:
for key, value in my_dict.items():
    print(f"{key}:{value}")
#values only:
for value in my_dict.values():
    print(value)


#6 iterating over a set
my_set = {1,2,3,4}
for item in my_set:
    print(item)


#7 using enumerate for index and value
fruits = ["apple", "banana","cherry"]
for index, fruit in enumerate(fruits):
    print(f"Index:{index}:{fruit}")


#8 iterating over multiple lists with zip
names = ["Alice","Bob", "Charlie"]
ages = [25,30,35]
for name, age in zip(names, ages):
      print(f"{name} is {age} years old.")


#9 iterating in reverse
#using range:
for i in range(10,0,-1):
    print(i)
#using reversed:
fruits = ["apple", "banana", "cherry"]
for fruit in reversed(fruits):
    print(fruit)


#10 iterating over a tuple
my_tuple = (1,2,3,4)
for item in my_tuple:
    print(item)


#11 nested for loops
matrix = [[1,2,3], [4,5,6], [7,8,9]]
for row in matrix:
    for num in row:
        print(num, end=" ")
print()


#12 using for with break
for num in range(10):
    if num == 5:
        break
print(num)


#13 using for with continue
for num in range(10):
    if num % 2 == 0:
        continue #skip even numbers
print(num)


#14 using for with else
for num in range(5):
    print(num)
else:
    print("Loop finished without break.")


#15 iterating over a file
with open("example.txt", "r") as file:
    for line in file:
        print(line.strip())


#17 list comprehension in a for loop
squares = [x**2 for x in range(5)]
print(squares)


#18 iterating over a list of dictionaries
people = [{"name": "Alice", "age": 25}, {"name": "Bob", "age":30}]
for person in people:
    print(f"{person['name']} is {person['age']} years old.")


#19 iterating over a range with float step (using numpy)
import numpy as np
for i in np.arange(0,1,0.1):
    print(i)


#21 using for with a counter
counter = 0
for num in range(10):
    counter+=1
    print(f"Count:{counter}")


#25 iterating over nested dictionaries
data = {
    "group1":{"name": "Alice", "age": 25},
    "group2":{"name": "Bob", "age": 30},
}
for group, info in data.items():
    for key, value in info.items():
        print(f"{group} {key}:{value}")