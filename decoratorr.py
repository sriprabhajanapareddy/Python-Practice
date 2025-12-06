def greet_decorator(func):
    def wrapper():
        print("good morning!")
        func()
        print("have a nice day!")
    return wrapper
@greet_decorator
def say_name():
    print("I am prabha")

say_name()


###################################

import time

def timer(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("time taken", end - start)
        return result
    return wrapper
@timer
def process_data():
    time.sleep(1)
    print("data processed")

process_data()
