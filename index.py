#Program to calculate the power of a number


# Get base and exponent from the user

base = float(input("Enter the base number: "))
exponent = int(input("ENter the exponent (n): "))

# Calculate power

result = base ** exponent

# Display the result

print(f"{base} raised to the power of {exponent} is {result}")