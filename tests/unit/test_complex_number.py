import pytest

from src.maths_framework.complex_number import ComplexNumber

@pytest.mark.parametrize(
    "real, imaginary",
    [
        (2, 3),
        (2.5, -3.5),
        (0, 0),
        (-13, -23),
    ],
)

def test_valid_type(real,imaginary):
    # Act 
        number = ComplexNumber(real,imaginary)
    #Assert
        assert number.real == real
        assert number.imaginary == imaginary
        
  
def test_add():
    #Arrange
        z1 = ComplexNumber(1,2)
        z2 = ComplexNumber(2,3)

    #Act
        result = z1.add(z2)
        
    #Assert
        assert result.real == 3
        assert result.imaginary == 5

def test_subtract():
    #Arrange
        z1 = ComplexNumber(1,2)
        z2 = ComplexNumber(2,3)

    #Act
        result = z1.subtract(z2)
        
    #Assert
        assert result.real == -1
        assert result.imaginary == -1   


def test_divide():
                
    #Arrange
        z1 = ComplexNumber(3,4)
        z2 = ComplexNumber(2,1)
    #Act
        result = z1.divide(z2)
        
    #Assert
        assert result.real == pytest.approx(2)
        assert result.imaginary == pytest.approx(1)

def test_multiply():
    #Arrange    
        z1 = ComplexNumber(3,4)
        z2 = ComplexNumber(2,1)

    #Act
        result = z1.multiply(z2)
        
    #Assert
        assert result.real == 2
        assert result.imaginary == 11

@pytest.mark.parametrize(
    "real, imaginary, expected",
    [
        (3, 4, 5.0),
        (0, 0, 0.0),
        (-3, -4, 5.0),
        (0, 5, 5.0),
    ],
)
def test_magnitude(real, imaginary, expected):
    # Arrange
    number = ComplexNumber(real, imaginary)

    # Act
    result = number.magnitude()

    # Assert
    assert result == pytest.approx(expected)

def test_conjugate():
    #Arrange    
        z1 = ComplexNumber(3,4)

    #Act
        result = z1.conjugate()
        
    #Assert
        assert result.real == 3
        assert result.imaginary == -4

def test_add_with_floats():
    #Arrange
        z1 = ComplexNumber(0.1,0.2)
        z2 = ComplexNumber(0.2,0.1)

    #Act
        result = z1.add(z2)
        
    #Assert
        assert result.real == pytest.approx(0.3)
        assert result.imaginary == pytest.approx(0.3)

@pytest.mark.parametrize(
    "real, imaginary, message",
    [
        ("Hello", 4, "Real must be a number"),
        (3, "Hello", "Imaginary must be a number"),
        (True, 2, "Real must be a number"),
        (3, False, "Imaginary must be a number"),
    ],
)
def test_constructor_invalid_type(real, imaginary, message):
    with pytest.raises(TypeError, match=message):
        ComplexNumber(real, imaginary)

@pytest.mark.parametrize(   
    "real, imaginary, message",
    [
        (float('inf'), 4, "Real must be finite"),
        (3, float('inf'), "Imaginary must be finite"),
        (float("nan"), 4, "Real must be finite"),
        (3, float("nan"), "Imaginary must be finite"),
    ],
)
def test_construct_non_finite(real,imaginary,message):
      with pytest.raises(ValueError, match= message):
              ComplexNumber(real,imaginary)
                         

                         
                         

def test_add_invalid_operand():
        #Arrange
            z1 = ComplexNumber(1,2)
            other = "hello"
        #Act and Assert
            with pytest.raises(TypeError):
                    z1.add(other)

def test_subtract_invalid_operand():
        #Arrange
            z1 = ComplexNumber(1,2)
            other = 5
        #Act and Assert
            with pytest.raises(TypeError):
                    z1.subtract(other)

def test_multiply_invalid_operand():
        #Arrange
            z1 = ComplexNumber(1,2)
            other = None
        #Act and Assert
            with pytest.raises(TypeError):
                    z1.multiply(other)

def test_divide_invalid_operand():
        #Arrange
            z1 = ComplexNumber(1,2)
            other = True
        #Act and Assert
            with pytest.raises(TypeError):
                    z1.divide(other)

def test_divide_by_zero():
        #Arrange
            z1 = ComplexNumber(1,2)
            other = ComplexNumber(0,0)
        #Act and Assert
            with pytest.raises(ZeroDivisionError):
                    z1.divide(other)

def test_multiply_by_zero():
    # Arrange
    z1 = ComplexNumber(3, 4)
    z2 = ComplexNumber(0, 0)

    # Act
    result = z1.multiply(z2)

    # Assert
    assert result.real == 0
    assert result.imaginary == 0


def test_multiply_by_identity():
    # Arrange
    z1 = ComplexNumber(3, 4)
    z2 = ComplexNumber(1, 0)

    # Act
    result = z1.multiply(z2)

    # Assert
    assert result.real == 3
    assert result.imaginary == 4


def test_divide_by_itself():
    # Arrange
    number = ComplexNumber(3, 4)

    # Act
    result = number.divide(number)

    # Assert
    assert result.real == pytest.approx(1.0)
    assert result.imaginary == pytest.approx(0.0)


def test_divide_fractional_result():
    # Arrange
    z1 = ComplexNumber(1, 1)
    z2 = ComplexNumber(3, 2)

    # Act
    result = z1.divide(z2)

    # Assert
    assert result.real == pytest.approx(5 / 13)
    assert result.imaginary == pytest.approx(1 / 13)


def test_double_conjugation():
    # Arrange
    number = ComplexNumber(3, 4)

    # Act
    result = number.conjugate().conjugate()

    # Assert
    assert result.real == 3
    assert result.imaginary == 4

