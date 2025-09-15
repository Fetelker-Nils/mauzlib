# multilib.py

from datetime import datetime

# =====================
# String-Klasse
# =====================
class Strings:
    @staticmethod
    def reverse(s: str) -> str:
        return s[::-1]

    @staticmethod
    def capitalize(s: str) -> str:
        return s.title()

    @staticmethod
    def count_vowels(s: str) -> int:
        return sum(1 for c in s.lower() if c in 'aeiouäöü')

    @staticmethod
    def is_palindrome(s: str) -> bool:
        s_clean = ''.join(c.lower() for c in s if c.isalnum())
        return s_clean == s_clean[::-1]

# =====================
# Mathe-Klasse
# =====================
class Mathe:
    @staticmethod
    def sum_list(numbers: list) -> float:
        return sum(numbers)

    @staticmethod
    def average_list(numbers: list) -> float:
        return sum(numbers) / len(numbers) if numbers else 0

    @staticmethod
    def factorial(n: int) -> int:
        if n < 0:
            raise ValueError("n muss >= 0 sein")
        result = 1
        for i in range(2, n+1):
            result *= i
        return result

    @staticmethod
    def is_prime(n: int) -> bool:
        if n <= 1:
            return False
        for i in range(2, int(n**0.5)+1):
            if n % i == 0:
                return False
        return True

    @staticmethod
    def gcd(a: int, b: int) -> int:
        while b:
            a, b = b, a % b
        return a

    @staticmethod
    def lcm(a: int, b: int) -> int:
        return abs(a*b) // Mathe.gcd(a, b) if a and b else 0

# =====================
# Listen-Klasse
# =====================
class Listen:
    @staticmethod
    def flatten(lst: list) -> list:
        result = []
        for item in lst:
            if isinstance(item, list):
                result.extend(Listen.flatten(item))
            else:
                result.append(item)
        return result

    @staticmethod
    def unique(lst: list) -> list:
        return list(dict.fromkeys(lst))

    @staticmethod
    def product(lst: list) -> float:
        result = 1
        for num in lst:
            result *= num
        return result

# =====================
# Zeit-Klasse
# =====================
class Zeit:
    @staticmethod
    def now() -> str:
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    @staticmethod
    def days_between(d1: str, d2: str, fmt="%Y-%m-%d") -> int:
        date1 = datetime.strptime(d1, fmt)
        date2 = datetime.strptime(d2, fmt)
        return abs((date2 - date1).days)
