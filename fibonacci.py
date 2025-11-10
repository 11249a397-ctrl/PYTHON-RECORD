first_number = int(input("Please enter the first number: "))
second_number = int(input("Please enter the second number: "))
limit = int(input("Number of Fibonacci numbers to print: "))

print(first_number, end=" ")
print(second_number, end=" ")

for i in range(limit - 2):
    fib_sum = first_number + second_number
    print(fib_sum, end=" ")
    first_number = second_number
    second_number = fib_sum
