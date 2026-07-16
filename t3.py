# # Question 3
# """ 3. Write a Python program to:  Create a function that used *args to take monthly salary of any number of months -> calculate_tax(*salaries)  This function calculates tax for each month (10% of salary). Use lambda and map() to calculate the tax and store the taxes into a list  Add all the taxes in the list and return the total tax from the function  Use exception handling while calculating tax to ensure valid numeric salary entries. o Handle TypeError  Handle all other errors """

def calculate_tax(*args):
    try:
        tax = list(map(lambda x: x * 0.10, args))
        total_tax = sum(tax)
        return total_tax
    except TypeError:
        print("Error: Invalid salary entry. Please provide numeric values.")
    except Exception as e:
        print(f"An error occurred: {e}")
li = [5000, 6000, 7000, 8000]
total_tax = calculate_tax(*li)
print(f"Total tax: {total_tax}")