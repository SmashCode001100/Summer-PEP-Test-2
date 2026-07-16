# Question 4
# Write a program that: a) Uses the map() function with a lambda to convert a list of temperatures in Celsius to Fahrenheit. Formula: F = (C × 9/5) + 32 b) Uses the filter() function with a lambda to keep only temperatures above 100°F from the result c) Prints both results 

c2f = lambda c: (c * 9/5) + 32
temp_C = [0, 25, 50, 75, 100]
temp_F = list(map(c2f, temp_C))
filtered_temp = list(filter(lambda x: x > 100, temp_F))

print(f"Temperatures in Fahrenheit: {temp_F}")
print(f"Filtered temperatures (above 100°F): {filtered_temp}")