sum = 0
print("Numbers from 1 to 20 which are not divisible by 2, 3, or 5:")
for i in range(1, 21):
    if i % 2 == 0 or i % 3 == 0 or i % 5 == 0:
        continue
    else:
        print(i)
        sum += i
print("Sum of numbers from 1 to 20 which are not divisible by 2, 3, or 5 =", sum)


