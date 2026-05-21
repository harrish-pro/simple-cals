# Simple Electricity Bill Calculator

# Get units consumed from user
units = float(input("Enter electricity units consumed: "))

# Cost per unit
rate_per_unit = 5

# Calculate total bill
bill = units * rate_per_unit

# Display result
print("Electricity Bill = Rs.", bill)