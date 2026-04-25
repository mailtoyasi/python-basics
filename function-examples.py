def greet():
    print("basic function code executed")

def greet_user(name):
    print(f"Hello, {name}!")

def add_numbers(a, b):
    return a + b

def power(base, exponent=2):
    return base ** exponent


def keyargument_fn(name, age):
    print(f"Name: {name}, Age: {age}")


def arbitrary_fn_sum_all(*numbers):
    return sum(numbers)

square = lambda x: x * x

# Calling the function
greet() 
greet_user("python user") 
print(add_numbers(100,150))
print(power(5))
print(keyargument_fn(age=50, name="python-user"))
print("arbitrary function sum result:", arbitrary_fn_sum_all(10,20,30,40,50,60,70))
print("lambda function call:", square(5))