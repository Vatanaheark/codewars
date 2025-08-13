#This kata is about multiplying a given number by eight if it is an even number and by nine otherwise.
def simple_multiplication(number) :
    if number % 2 == 0:
        return number * 8
    else:
        return number * 9
    


'''
You are required to create a simple calculator that returns the result of addition, subtraction, multiplication or division of two numbers.

Your function will accept three arguments:
The first and second argument should be numbers.
The third argument should represent a sign indicating the operation to perform on these two numbers.
'''
def calculator(x, y, operation):
    if type(x) not in [int, float] or type(y) not in [int, float]:
        return "unknown value"

    if operation == "+":
        return x + y
    elif operation == "-":
        return x - y
    elif operation == "*":
        return x * y
    elif operation == "/":
        if y == 0:
            return "unknown value"
        return x / y
    else:
        return "unknown value"
    



'''Write a function that takes an array of numbers and returns the sum of the numbers. The numbers can be negative or non-integer. If the array does not contain any numbers then you should return 0.'''

def sum_array(numbers):
    total = 0
    
    for num in numbers:
        total += num

    return total
