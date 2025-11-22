print('Welcome to the Python GitHub Assignment!')
hours = input("How many hours did you study today? ")
# Convert the input to a number
try:
    hours = float(hours)
except ValueError:
    print("please enter a valid number.")
    exit()


# Calculate weekly study hours
weekly_hours = hours * 7
print(f"You are on track to study {weekly_hours} hours this week.")