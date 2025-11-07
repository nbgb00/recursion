#1
def countdown(n):
    if n<=0:
        print("Blast off!")
    else:
        print(n)
        countdown(n-1)

countdown(5)


#2
def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n-1)

print(factorial(5))


#3
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(6))


#4
def sum_of_digits(n):
    if n == 0:
        return 0
    return n%10 + sum_of_digits(n//10)

print(sum_of_digits(1234))


#5
def reverse_string(s):
    if len(s) == 0:
        return s
    return s[-1] + reverse_string(s[:-1])

print(reverse_string("hello"))


#6
def power(x, n):
    if n == 0:
        return 1
    return x * power(x, n-1)

print(power(2,3))


#7
def is_palindrome(s):
    if len(s) <= 1:
        return True
    return s[0] == s[-1] and is_palindrome(s[1:-1])

print(is_palindrome("racecar"))


#9
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a%b)

print(gcd(48,18))


#11
def sum_list(lst):
    if not lst:
        return 0
    return lst[0]+ sum_list(lst[1:])

print(sum_list([1,2,3,4]))


#12
def print_nested_list(lst):
    for item in lst:
        if isinstance(item, list):
            print_nested_list(item)
        else:
            print(item)


#13
def decimal_to_binary(n):
    if n == 0:
        return ""
    return decimal_to_binary(n//2) + str(n%2)

print(decimal_to_binary(13))


#15
import os

def list_files(directory):
    for entry in os.listdir(directory):
        path = os.path.join(directory, entry)
        if os.path.isdir(path):
            list_files(path)
        else:
            print(path)

# list_files("/path/to/directory")
