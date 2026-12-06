#inventory.py
#reflection:
#1. I was supprised how different it was from things like excel. Python can grab without knowing the length with inventory[-1] and can easily grow and shrink with .append() and .remove().
# I once had to filter daily saled in my last job as a plant livestreamer because they were trying to determin what days to stream with the highest profits. I was copying rows and calculating in excel, where with a python list, I could do it in seconds and more easilty return when th data changes in an extra day with lists.


print("---Exercise 1: Build the list ----")

inventory = ["pen","notebook","stapler","tape","market"]
print(inventory)
print(len(inventory))

print("---Exercise 2: Index practice ----")
print(inventory[0])
print(inventory[-1])
middle = len(inventory) // 2
print(inventory[middle])



print("---Exercise 3: Slicing practice ----")
print(inventory[:3])
print(inventory[:-2])
print(inventory[::2])

print("---Exercise 4: Modifying the list ----")
inventory.append("envelope")
print(inventory) #output after appending "envelope"
inventory.remove("tape")
print(inventory)

print("---Exercise 5: Tuple Comparison ----")
coords = (40.7128, -740060)

try:
    coords[0] = 99
except TypeError as error:
    print("TypeError caught:",error)
    print("Tupples")

print("---Exercise 6: Reflection ----")
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
average = total / count

print(f"Total: {total}")
print(f"Count: {count}")
print(f"Average: {average}")
print(f"best: {max(sales)}")
print(f"worst: {min(sales)}")

print("---Exercise 7: Accumulator pattern ----")

prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discount = []
for price in prices:
    discount.append(round(price * 0.9, 2))

print("Original prices:", prices)
print("Discount:", discount)

print("---Exercise 8: Filter above a threshold")
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]

high_sales = []
for day in sales:
    if day > 300:
        high_sales.append(day)

print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))
