# write a program to get the details of the given crude oil data.
s1 = '''Date,Country,Production(barrels/day),Price(USD/barrel)
2025-01-01,USA,11800000,78.2
2025-01-01,Saudi Arabia,10300000,80.1
2025-01-01,Russia,9500000,77.8
2025-01-01,Canada,4600000,75.5
2025-01-01,Iraq,4300000,79.3
2025-02-01,USA,11950000,79.6
2025-02-01,Saudi Arabia,10200000,81.2
2025-02-01,Russia,9400000,78.1
2025-02-01,Canada,4650000,76.4
2025-02-01,Iraq,4350000,80.0'''

#using split funtion 
lines = s1.splitlines()
# using len function to know the num of lines and -1 is to exclude the header
print(len(lines)-1)