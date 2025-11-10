fruits=["apple","strawberry","banana","cherry"]
List=[]
for x in fruits:
    if "a"in x:
        List.append(x)
        print(List)
fruits.insert(4,"kiwi")
print(" List",fruits)