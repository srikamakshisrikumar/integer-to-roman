class IntegerToRoman:
    # Class attribute: Roman numeral mappings
    roman_map = [
        (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
        (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
        (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")
    ]

    def __init__(self, number):
        """Initialize with the integer value."""
        if not isinstance(number, int):
            raise TypeError("Input must be an integer.")
        if number <= 0 or number > 3999:
            raise ValueError("Number must be between 1 and 3999.")
        self.number = number

    def convert(self):
        """Convert the integer to a Roman numeral."""
        result = ""
        n = self.number
        for value, symbol in self.roman_map:
            while n >= value:
                result += symbol
                n -= value
        return result

    def __str__(self):
        """String representation of the Roman numeral."""
        return self.convert()


# Example usage
num1 = IntegerToRoman(1994)
print(f"1994 in Roman is: {num1}")   # Output: MCMXCIV

num2 = IntegerToRoman(58)
print(f"58 in Roman is: {num2}")     # Output: LVIII