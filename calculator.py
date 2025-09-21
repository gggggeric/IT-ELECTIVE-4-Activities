import math

print("=" * 40)
print("CIRCLE AREA CALCULATOR")
print("=" * 40)

# Get input from user
radius = float(input("Enter the radius of the circle: "))

# Calculate circle properties
area = math.pi * radius ** 2
circumference = 2 * math.pi * radius
diameter = 2 * radius

# Display results
print("\n" + "=" * 40)
print("RESULTS")
print("=" * 40)
print(f"Radius:       {radius:>10.2f}")
print(f"Diameter:     {diameter:>10.2f}")
print(f"Circumference:{circumference:>10.2f}")
print(f"Area:         {area:>10.2f}")
print("=" * 40)