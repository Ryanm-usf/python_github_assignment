# Python GitHub Assignment Program
# This program asks the user for daily study hours,
# converts the input into a number, calculates weekly study hours,
# and displays the results clearly.

print("Welcome to the Python GitHub Assignment!")

# Ask the user for daily study hours
hours = input("How many hours did you study today? ")

# Try to convert the input to a number
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Calculate weekly study hours
weekly_hours = hours * 7

# Display the result clearly to the user
print(f"You are on track to study {weekly_hours} hours this week.")