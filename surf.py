price_per_hour = 100  # DH per person

name = input("Your name: ")
people = int(input("How many people? "))
hours = float(input("How many hours? "))

total = people * hours * price_per_hour

print("Hello", name)
print("Total =", total, "DH")
