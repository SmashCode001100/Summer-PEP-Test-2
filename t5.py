# Question 5
# Write a generator function fibonacci(n) that yields the first n Fibonacci numbers. Use it with a for loop and also demonstrate using next() manually for the first 4 values
def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b
for num in fibonacci(10):
    print(num, end=" ")
print("Using next():")
gen = fibonacci(10)
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))

