import math

# Create class Circle
class Circle:

    # Constructor with radius
    def __init__(self, radius):
        self.radius = radius

    # Function to calculate area
    def area(self):
        return math.pi * self.radius * self.radius

    # Function to calculate perimeter (circumference)
    def perimeter(self):
        return 2 * math.pi * self.radius


# Take input from user
r = float(input("Enter the radius: "))

# Create object
c = Circle(r)

# Display results
print("Area =", c.area())
print("Perimeter =", c.perimeter())