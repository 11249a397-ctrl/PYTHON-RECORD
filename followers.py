
followers = int(input("Enter number of followers: "))
followers_per_person = int(input("Enter followers per person: "))
extra_percentage = float(input("Enter extra percentage (e.g., 10 for 10%): "))


base_reach = followers * followers_per_person
total_reach = base_reach + (base_reach * extra_percentage / 100)


print("Total Estimated Reach =", int(total_reach))
