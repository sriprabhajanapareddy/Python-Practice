#1. Count number of lines (excluding header) => 10
#2. Find average crude oil price
#3. Add a new row "2025-03-01,USA,12000000,81.5" at the end of the existing file
#4. Display the total production per country.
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

#1. Count number of lines (excluding header) => 10
lines = s1.splitlines()
print(len(lines)-1)


#2.find average crude oil price.
lines = s1.splitlines()[1:]
price = [float(line.split(',')[3])for line in lines]
average = sum(price)/len(price)
print(average)


