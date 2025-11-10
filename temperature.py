temperatures = [32, 34, 29, 31, 28, 33, 35, 36, 30, 28, 31, 32, 34, 35, 29, 30]
average_temp = sum(temperatures) / len(temperatures)
days_above_avg = sum(1 for temp in temperatures if temp > average_temp)
temp_difference = max(temperatures) - min(temperatures)

print("Average Temperature =", average_temp)
print("Days Above Average =", days_above_avg)
print("Temp Difference =", temp_difference)
