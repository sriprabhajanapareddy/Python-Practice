# write a program to list the elements whose length is grater then 5.
cities = ['hyderabad','chennai','goa','vizag','ladak']

for i in cities:
    if len(i) > 5:
        print(i)

#converting list comprehension.
print([ i for i in cities if len(i) > 5])



# write to to create a dictionary with the keys from the given data structure and values as lenth of the elements.
_cities = ['hyderabad','chennai','goa','vizag','ladak']

result = {}

for city in cities:
    result[city] = len(city)

print(result)

#converting to dictionary comprehention.
print({city : len(city) for city in cities})