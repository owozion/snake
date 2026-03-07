# Exercise 1: Personal Information

# 1. Ask for and store personal information
name = input("Enter your name: ")
age = input("Enter your age: ")
favorite_color = input("Enter your favorite color: ")

# 2. Convert age to an integer to perform math
# We use int() because input() always returns a string by default
age_int = int(age)

# 3. Calculate age in 5 years
age_in_five_years = age_int + 5

# 4. Display the results
print("\n--- Your Profile ---")
print(f"Name: {name}")
print(f"Current Age: {age_int}")
print(f"Favorite Color: {favorite_color}")
print(f"In 5 years, you will be {age_in_five_years} years old!")