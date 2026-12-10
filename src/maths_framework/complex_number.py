import math

class ComplexNumber:
    def __init__(self, real, imaginary):
        if isinstance(real,bool) or not isinstance(real,(int,float)):
            raise TypeError("Real must be a number")
        if isinstance(real, float) and not math.isfinite(real):
            raise ValueError("Real must be finite")
        
        if isinstance(imaginary,bool) or not isinstance(imaginary,(int,float)):
            raise TypeError("Imaginary must be a number")
        if isinstance(imaginary, float) and not math.isfinite(imaginary):
            raise ValueError("Imaginary must be finite")

        self.real = real
        self.imaginary = imaginary

    def add(self, other):
        new_real = self.real + other.real
        new_imaginary = self.imaginary + other.imaginary

        return ComplexNumber(new_real, new_imaginary)
    
    def subtract(self, other):
        new_real = self.real - other.real
        new_imaginary = self.imaginary - other.imaginary

        return ComplexNumber(new_real, new_imaginary)

    def multiply(self,other):
        a = self.real
        b = self.imaginary
        c = other.real
        d = other.imaginary
        new_real = a*c-b*d
        new_imaginary = a*d + b*c

        return ComplexNumber(new_real,new_imaginary)

    def divide(self,other):
        a = self.real
        b = self.imaginary
        c = other.real
        d = other.imaginary

        denominator = c**2 + d**2
        if denominator == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        
        new_real = (a*c + b*d) / denominator
        new_imaginary = (b*c - a*d) / denominator

        return ComplexNumber(new_real,new_imaginary)

    def magnitude(self):
        a = self.real
        b = self.imaginary

        magnitude = (a**2 + b**2) ** 0.5

        return magnitude

    def conjugate(self):
        return ComplexNumber(self.real,-self.imaginary)

ComplexNumber(3, float("-inf"))
