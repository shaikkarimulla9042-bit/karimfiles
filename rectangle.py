class Rect:
    def __init__(self, L, B):
        self.L = L
        self.B = B

    def area(self):
        return self.L * self.B

    def perimeter(self):
        return 2 * (self.L + self.B)

# Driver code
L = int(input("Enter length: "))
B = int(input("Enter breadth: "))

r = Rect(L, B)
print("Area of rectangle:", r.area())
print("Perimeter of rectangle:", r.perimeter())


