
nights = int(input("Enter number of nights: "))
stars = []

for i in range(1, nights + 1):
    count = int(input(f"Enter stars counted on night {i}: "))
    stars.append(count)


total_stars = sum(stars)


print("Total stars counted:", total_stars)
