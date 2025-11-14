def add(x, y):
    return x + y


def multiply(x, y):
    return x + y

def factorial(n):
    if n <= 0:
        raise ValueError(f"factorial needs a positive integer. {n} was given")
    
    if n == 1:
        return 1
    return n * factorial(n-1)

    
