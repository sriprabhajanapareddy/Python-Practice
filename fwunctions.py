# write a function that takes a list a input and return even numbers from it as a list.

def get_even_numbers(numbers):
    evens = []
    for num in numbers:
        if num % 2 == 0:
            evens.append(num)
    return evens
    
numbers = [1, 2, 3, 4, 5, 6]
print(get_even_numbers(numbers))

