import random
num=random.random()
num=num*100
print(num)
import random
num=random.randint(0,9)
print(num)
import random
num1=random.randint(0,1000)
num2=random.randint(0,1000)
newrand=num1/num2
print(newrand)
import random
num = random.randrange(0,100,5)
print(num)
import random
colour = random.choice(["red","black","blue"])
print(colour)
import random
value = random.choice(["h", "t"])
choice = input("Make your choice!!(h or t) ").lower()
if value == choice:
    print("You win")
else:
    print("Bad luck")
if value == "h":
    print("The computer selected heads")
elif value =="t":
    print("The computer selected tails")





