import math
def validate_number(value:object,name:str) -> None : 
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



def validate_positive_number(value: object, name: str) -> None:
    """Validate that a value is a positive finite real number.

Args:
    value: The value to validate.
    name: The name of the parameter.

Raises:
    TypeError: If the value is not a valid numerical type.
    ValueError: If the value is not finite or is zero or negative.
"""
    validate_number(value,name)

    if value <= 0:
        raise ValueError(f"{name} must be positive")


def validate_sample_count(value: object) -> None:
    """Validate the number of screen sample points.

Args:
    value: The sample count to validate.

Raises:
    TypeError: If the value is not an integer or is a Boolean.
    ValueError: If the value is smaller than two.
"""
    if isinstance(value,bool) or not isinstance(value,int):
         raise TypeError("Sample count must be an integer")
    
    if value < 2:
         raise ValueError("Sample count must be at least 2")
    
    
        
     