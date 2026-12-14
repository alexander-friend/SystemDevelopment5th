"""
Test suite for the Calculator class.
"""

import pytest
from calculator.calculator import Calculator, InvalidInputException

@pytest.fixture
def calc():
    """Fixture to create a Calculator instance."""
    return Calculator()

class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self, calc):
        """Test adding two positive numbers."""
        # Arrange
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self, calc):
        """Test adding two negative numbers."""
        # Arrange
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self, calc):
        """Test adding positive and negative numbers."""
        # Arrange
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self, calc):
        """Test adding negative and positive numbers."""
        # Arrange
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self, calc):
        """Test adding positive number with zero."""
        # Arrange
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self, calc):
        """Test adding zero with positive number."""
        # Arrange
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self, calc):
        """Test adding floating point numbers."""
        # Arrange
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)

    @pytest.mark.parametrize("a,b", [(1000001, 2), (2, 1000001), (-1000001, 2), (2, -1000001)])
    def test_out_of_range_addition(self, calc, a, b):
        """Test adding numbers that exceed the max limit."""

        with pytest.raises(InvalidInputException, match="outside the valid range"):
            getattr(calc, "add")(a, b)
        


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self, calc):
        """Test subtracting positive numbers."""

        # Arrange
        a = 10
        b = 4
        expected = 6

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a,b", [(1000001, 2), (2, 1000001), (-1000001, 2), (2, -1000001)])
    def test_out_of_range_subtraction(self, calc, a, b):
        """Test subtracting numbers that exceed the max limit."""
       
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            getattr(calc, "subtract")(a, b)


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self, calc):
        """Test multiplying positive numbers."""

        # Arrange
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a,b", [(1000001, 2), (2, 1000001), (-1000001, 2), (2, -1000001)])
    def test_out_of_range_multiplication(self, calc, a, b):
        """Test multiplying numbers that exceed the max limit."""
       
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            getattr(calc, "multiply")(a, b)



class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self, calc):
        """Test dividing positive numbers."""
        
        # Arrange
        a = 10
        b = 2
        expected = 5

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected

    @pytest.mark.parametrize("a,b", [(1000001, 2), (2, 1000001), (-1000001, 2), (2, -1000001)])
    def test_out_of_range_division(self, calc, a, b):
        """Test dividing numbers that exceed the max limit."""
       
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            getattr(calc, "divide")(a, b)

    def test_divide_by_zero(self, calc):
        """Test dividing by zero raises ValueError."""
        
        # Arrange
        a = 10
        b = 0

        # Act & Assert
        with pytest.raises(ValueError, match="^Cannot divide by zero$"):
            calc.divide(a, b)

class TestInvalidInput:
    """Tests for invalid input handling."""
    
    def test_add_greater_than_max(self, calc):
        """Test adding numbers that exceed the max limit."""

        #Arrange
        a = 1000002
        b = 2

        #Act & Assert
        with pytest.raises(InvalidInputException, match="outside the valid range"):
            calc.add(a, b)

    def test_add_less_than_min(self, calc):
        """Test adding numbers that are below the min limit."""

        #Arrange
        a = -1000002
        b = -2

        #Act & Assert
        with pytest.raises(InvalidInputException):
            calc.add(a, b)

    def test_at_min_boundary(self, calc):
        """Test adding numbers at the minimum boundary."""
        
        # Arrange
        a = -1000000
        b = 0
        expected = -1000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_at_max_boundary(self, calc):
        """Test adding numbers at the maximum boundary."""
        
        # Arrange
        a = 1000000
        b = 0
        expected = 1000000

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected


