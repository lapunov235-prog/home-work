class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        area = self.width * self.height
        return area

    def perimeter(self):
        perimeter = 2 * (self.width + self.height)
        return perimeter

    def is_square(self):
        if self.width == self.height:
            return 'Это квадрат'
        return 'Это не квадрат'

    def rotate(self):
        self.width, self.height = self.height, self.width

    def __str__(self)
        return f"ширина = {self.width}, длина = {self.height}"


rect = Rectangle(2, 3)
print(f"Исходный прямоугольник: {rect}")
print(f"Периметр = {rect.perimeter()}")
print(f"Площадь = {rect.area()}")
print(rect.is_square())

rect.rotate()
print(f"После поворота: {rect}")