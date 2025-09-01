def calculate_average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)

def is_even(number):
    return number % 2 == 0