# Raj has five friends. Ask each for their birthday, store it with their name, and print.

# List of Raj's five friends
friends = ["Amit", "Sara", "John", "Priya", "Karan"]

# Dictionary to store name -> birthday
birthdays = {}

# Ask and store
for name in friends:
    bday = input(f"Enter {name}'s birthday (e.g., 12 March): ")
    birthdays[name] = bday

# Print the birthdays
print("\nBirthdays of Raj's friends:")
for name, bday in birthdays.items():
    print(f"{name}: {bday}")
    birthdays = {
    "Amit": "12 March",
    "Sara": "5 July",
    "John": "23 January",
    "Priya": "30 September",
    "Karan": "14 November"
}

print("Birthdays of Raj's friends:")
for name, bday in birthdays.items():
    print(f"{name}: {bday}")