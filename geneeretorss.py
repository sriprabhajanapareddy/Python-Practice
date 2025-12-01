#write a program to get the details o given employ name.
employe_data = '''NAME-AGE-SALARY-LOCATION 
Kumar-21-15000-banglore
Sai-21-15000-hyderabad
Prabha-25-17000-chennai
Nirmala-28-25000-banglore
Hari-35-10000-hyderabad'''

'''
algotham
--------
*input-> multi line string which contains employee info.
*input-> employee name (prabha).
*loop over the lines of the input string.
*use splitlines()or split('\n')method to split with lines.
*check if the line contains the required employee name.
* if yes,split the line with hypen(-).
* store the relevent information based on indexing and disply it.'''

name = "prabha"

for line in employe_data.splitlines():
    if name in line:
        info = line.split('-')
        print({'name':info[0],'age':info[1],'salary':info[2],'location':info[3]})





data = input(name)
print(name)