class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # Overflow case
        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        # Determine sign
        negative = (dividend < 0) != (divisor < 0)

        # Convert to positive
        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        while dividend >= divisor:
            value = divisor
            multiple = 1

            # Double the divisor using addition
            while dividend >= value + value:
                value += value
                multiple += multiple

            dividend -= value
            quotient += multiple

        if negative:
            quotient = -quotient

        return quotient