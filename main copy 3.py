# Ask user to input the 3 sides of a triangle
x = float(input("Enter the 1st side"))
y = float(input("Enter the 2nd side"))
z = float(input("Enter the 3rd side"))

# If all sides are equal print Equilateral
if x == y == z:
    print("Equilateral")
    
# If two sides are qual print Isosceles
if x == y or x == z or z == x:
    print("Isossceles")

# If no sides are equal print Scalene
else:
    print("Scalene")