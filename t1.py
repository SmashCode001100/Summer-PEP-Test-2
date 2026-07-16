#  QUESTION 1
# Using list comprehension, create a list of all numbers from 1 to 50 that are divisible by 3. Print the list and also print its length. 

x = [i for i in range(1, 51) if i % 3 == 0]
print(f"List: {x}")
print(f"Length: {len(x)}")