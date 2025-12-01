# write a program to print to the squares of every element in a list.
# input = [1, 2, 3, 4]
# output = [1, 4, 9, 16]

'''
algorithm:
---------
* create an empty list to the store the output.
* loop over the element of the input list.
* perform square of the element.
* append the output o the new list.
* repeat the above process for all the elements of list.
'''
input_list = [1, 2, 3, 4]
output_list = []


for i in input_list:
	square = i ** 2
	output_list.append(square)

print(output_list)