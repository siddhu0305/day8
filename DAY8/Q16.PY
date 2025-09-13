#  Write a Python program to find the repeated items of a tuple
my_tuple = (1, 2, 3, 2, 4, 5, 3, 6, 7, 1)
repeated_items = []
seen_items = set()

for item in my_tuple:
    if item in seen_items:
        if item not in repeated_items:
            repeated_items.append(item)
    else:
        seen_items.add(item)

print(f"The repeated items in the tuple are: {repeated_items}")
