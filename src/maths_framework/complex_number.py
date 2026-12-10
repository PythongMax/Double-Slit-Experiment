from __future__ import annotations

import math

class ComplexNumber:
    """Represent a complex number in Cartesian form.

    A complex number consists of a real and an
    imaginary component, expressed as a + bi.

    Attributes:
        real: The real component.
        imaginary: The imaginary component.
    """ 
    def __init__(self, real:int|float, imaginary:int|float) -> None:
        """Initialize a complex number.

        Args:
            real: The real component.
            imaginary: The imaginary component.

        Raises:
            TypeError: If either component is not a valid numerical type.
            ValueError: If either component is infinite or NaN.
      """
        self._validate_number(real, "Real")
        self._validate_number(imaginary, "Imaginary")
        
        self.real = real
        self.imaginary = imaginary

    @staticmethod
    def _validate_number(value:object,name:str) -> None : 
        """Validates only finite floats or integers.
        
            Args:
                value: Either the real or imaginary component.
                name: The name of the component.
        
            Raises:
                TypeError: If either component is not a valid numerical type.
                ValueError: If either component is infinite or NaN.
            """
        if isinstance(value,bool) or not isinstance(value,(int,float)):
            raise TypeError(f"{name} must be a number")
        
        if isinstance(value,float) and not math.isfinite(value):
            raise ValueError(f"{name} must be finite")

    @staticmethod
    def _validate_operand(other:object) -> None:
        """Validates only Complex Numbers.
                
        Args:
            other: Random object.
            
        Raises:
            TypeError: If the object is not a Complex Number.
        """

        if not isinstance(other,ComplexNumber):
            raise TypeError(f"Operand must be a complex number")

    def add(self, other:ComplexNumber) ->ComplexNumber:
        """Add another complex number to this number.

        Args:
            other: The complex number to add.

        Returns:
            A new ComplexNumber representing the sum.

        Raises:
            TypeError: If other is not a ComplexNumber.
        """
        
        self._validate_operand(other)

        new_real = self.real + other.real
        new_imaginary = self.imaginary + other.imaginary

        return ComplexNumber(new_real, new_imaginary)
    
    def subtract(self, other:ComplexNumber) -> ComplexNumber:
        """Subtract this complex number to other.

        Args:
            other: The complex number to be subtracted.

        Returns:
            A new ComplexNumber representing the difference.

        Raises:
            TypeError: If other is not a ComplexNumber.
        """
        self._validate_operand(other)

        new_real = self.real - other.real
        new_imaginary = self.imaginary - other.imaginary

        return ComplexNumber(new_real, new_imaginary)

    def multiply(self,other:ComplexNumber) -> ComplexNumber:
        """Multiply this complex number to other.
        
        Args:
            other: The complex number to be multiplied.
        
        Returns:
            A new ComplexNumber representing the product.
        
        Raises:
            TypeError: If other is not a ComplexNumber.
            """
        
        self._validate_operand(other)

        a = self.real
        b = self.imaginary
        c = other.real
        d = other.imaginary
        new_real = a*c-b*d
        new_imaginary = a*d + b*c

        return ComplexNumber(new_real,new_imaginary)

    def divide(self,other:ComplexNumber) -> ComplexNumber:
        """Divide this complex number to other.
                
        Args:
            other: The complex number to be divided.
                
        Returns:
            A new ComplexNumber representing the quotient.
                
        Raises:
            TypeError: If other is not a ComplexNumber.
            ZeroDivisionError: If other and self are 0
        """

        self._validate_operand(other)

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

    def magnitude(self) -> float:
        """The magnitude of a Complex Number.
                        
            Returns:
                The magnitude of the Complex Number
        """
        a = self.real
        b = self.imaginary

        magnitude = (a**2 + b**2) ** 0.5

        return magnitude

    def conjugate(self) -> ComplexNumber:
        """The conjugate of a Complex Number.
                                
        Returns:
            The conjugate of the Complex Number
        """
        return ComplexNumber(self.real,-self.imaginary)
