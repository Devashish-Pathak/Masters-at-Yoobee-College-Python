class Box:
    def __init__(self, length, width, height):
        self.length = length
        self.width = width
        self.height = height

    def calculate_area(self):
        return 2 * (self.length * self.width +
                    self.width * self.height +
                    self.height * self.length)

    def calculate_perimeter(self):
        return 4 * (self.length + self.width + self.height)

    def print_dimensions(self):
        print(f"Length: {self.length}, Width: {self.width}, Height: {self.height}")


# Using the class
box = Box(5, 3, 2)
print(box.calculate_area())
print(box.calculate_perimeter())
box.print_dimensions()