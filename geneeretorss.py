#write a program to get the details o given employ name.
employe_data = '''NAME-AGE-SALARY-LOCATION 
Kumar-21-15000-banglore
Sai-21-15000-hyderabad
Prabha-25-17000-chennai
Nirmala-28-25000-banglore
Hari-35-10000-hyderabad'''


lines = employe_data.split("\n")
headers = lines[0].split("-")
result = []

for line in lines[1:]:
    value = line.split("-")
    emp_dict = dict(zip(headers, value))
    result.append(emp_dict)

for emp in result:
    print(emp)


from unittest import result

####################################################

#example for decorator


def add(values):
    for i in values:
        if i % 2 == 0:
            yield i

numbers = add([100])
for ele in numbers:
    print(ele)
