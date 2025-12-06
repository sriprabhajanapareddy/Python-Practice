# write a program to list all the even numbers of the list.
input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for i in input_list:
    if i % 2 == 0:
        print(i)

# write program to list all the even numbers in one list and all odd numbers in one list.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even = []
odd = []

for j in numbers:
    if j % 2 == 0:
        even.append(j)
    else:
        odd.append(j)


print(even,odd)



# write a program to print vowels in the given string.
name = "my name is janapareddy prabha"

for i in name:
    if i in "aeiou":
        print(i)




#write a program to list all the even nmbers in one list and all odd numbers in list .
input_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

even_numbers_list = []
odd_numbers_list = []

for i in input_list:
    if i % 2 == 0:
        even_numbers_list.append(i)
    else:
        odd_numbers_list.append(i)

print(even_numbers_list)
print(odd_numbers_list)
