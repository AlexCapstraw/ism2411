#1. The first bug I spotted was the missing colon on the for loop, I saw this at a glance and did not need anything such as a traceback, loop, or ai to catch it. Thaat tells me that im better at spotting things in the code that are missing but I struggle to catch things that are wrong. But on longer programs I would probably miss a lot more.
#2. It takes a price and the teir and returns the discount they will reaceave with any teir besides bronze, silver, and gold returning no discount. A colleague could probly mostly use it but would struggle to know some of the more in depth detail required for it such as the case sensivity of the teir names.
#3.  I disclose that artificial intelligence was uses to complete this assignment in exercise 5 to help explain an error. The use of ai helpted to build my understanding, it allowed me to get a better explination of the errors so I could use my own coding knowlage along with the explained error to find all the bugs in the code.
#Exercise 1

# Define Calculate t fraction

def calculate_tax(price, rate):
    return price * rate

# calling the function

tax1 = calculate_tax(100, 0.07)
tax2 = calculate_tax(250, 0.08)

print(f"Tax on $100 at 7%: ${tax1:.2f}") # 7.00
print(f"Tax on $250 at 8%: ${tax2:.2f}") # 20.00
print(f"Another Tax: ${calculate_tax(150, 0.05):.2f}") # 7.50

# Exercise 2

def apply_discount(price, tier):
    if tier == "gold":
        return price * 0.85  # 15% discount
    elif tier == "silver":
        return price * 0.90  # 10% discount
    elif tier == "bronze":
        return price * 0.95  # 5% discount
    else:
        return price  # no discount

# calling the function

price = 200
tiers = ["gold", "silver", "bronze", "none"]

for tier in tiers:
    print(f"{tier}: ${apply_discount(price, tier):.2f}")

# exercise 3

#Write it out manually first, then refactor into a function

discount = apply_discount(200, "gold")
tax = calculate_tax(discount, 0.07)
after_tax = discount + tax
print(f"After gold discount: ${discount:.2f}")
print(f"After Tax: ${after_tax:.2f}")

#refactor into a function (fix problems here)
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    tax_amount = calculate_tax(discounted, tax_rate)
    total_price = discounted + tax_amount
    return total_price

print(f"Final price: ${final_price(200, 'gold', 0.07):.2f}")

#exercise 4

orders = [(200, "gold"), (150, "silver"), (100, "bronze"), (500, "none")]

for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Final price for ${price} {tier}: ${total:.2f}")

#exercise 5
#a. I believe that the 3 bugs from first glance is 1. the total calculation is wrong, 2. there is a missing colin causing a syntax Error, the final one 3. is the missing = in line 15. 
#b. ai explinatio "The error message indicates that Python has encountered a syntax error on line 10 of the broken_sales.py file. A syntax error occurs when the code does not follow the grammatical rules of the Python programming language. Python must be able to understand the structure of each statement before it can execute the program.
#In this case, the error points to a for loop that is intended to go through the items in the sales list. A for loop allows Python to repeat a set of instructions for each item in a collection. However, Python expects loops to follow a specific structure, and if something is missing or written incorrectly, it cannot interpret the statement properly.
#When Python encounters this kind of error, it identifies the line where it detects the problem and stops running the program. The line number helps you locate the area that needs to be examined, although the actual mistake can sometimes involve the structure of the statement itself or something immediately before it
#Because the program stops when it encounters a syntax error, the instructions that follow that point will not execute normally. Understanding this error involves recognizing how Python interprets statements, how loops are structured, and why correct syntax is necessary for the program to run successfully." (the ai was being like super vauge)"
#c. sales = [120, 80, 250, 175, 90]

#total = 0   
#for sale in sales:
#    total += sale  # (add +)
#print(f"Total: ${total}")

#count = 0
#for sale in sales: #(add :)
#    count += 1
#print(f"Count: {count}")

#i = 0
#while i < len(sales): #(eliminate the =))
#    print(sales[i])
#    i += 1
#d. This program suffered from 3 main problems, the first one was that the total was set to equal sale and not total += sale, the second was the missing colon at the end of the loop, and the third was that there was a <= instead of just an <. Ai was super helpful in pointing me in the durrection of some but not all of these errors, but all around it was a super helpful tool in debuging the code.

#exercise 6

x = 100 #apple


def double_it():
    x = 999
    return x * 2

print(x)
print(double_it())
print(x)
