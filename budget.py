
total_budget = float(input("Enter total budget: "))
marketing_ratio = float(input("Enter Marketing ratio: "))
development_ratio = float(input("Enter Development ratio: "))
operations_ratio = float(input("Enter Operations ratio: "))

total_ratio = marketing_ratio + development_ratio + operations_ratio

marketing_budget = (marketing_ratio / total_ratio) * total_budget
development_budget = (development_ratio / total_ratio) * total_budget
operations_budget = (operations_ratio / total_ratio) * total_budget


print(f"Marketing budget: {marketing_budget:.2f}")
print(f"Development budget: {development_budget:.2f}")
print(f"Operations budget: {operations_budget:.2f}")
