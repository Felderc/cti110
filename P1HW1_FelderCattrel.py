# Cattrel Felder
# 9/16/2025
# P1HW1
# Get numeric input from the user and perform math calculations

print ("----------Calculating Exponents---------")
print ()
print ()

# Get base value (int) from the user
base_value = int(input("Enter the integer as a base value: "))

# Get exponent (int) from the user
exponent = int(input("Enter the integer as a exponent: "))

# Perform the exponent math
solution = base_value**exponent

# Display the results to the user
print ()
print ()
print(base_value, "raised to the power of",exponent, "is", solution, "!!")

print ()
print ()
print ()

print ("----------Addition and Subtraction---------")
print ()
print ()

# Get three integers from the user
starting_int = int(input("Enter the starting integer: "))
add_int = int(input("Enter the integer to add: "))
subtract_int = int(input("Enter the integer to subtract: "))

# Display the results to the user
print (starting_int, "+", add_int, "-", subtract_int, "is equal to", starting_int + add_int - subtract_int)
