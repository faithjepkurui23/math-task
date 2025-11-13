def factorial(n):
    """Return factorial of n."""
    if n<0:
        return "Factorial not defined for negative numbers"
    elif n == 0 or n== 1:
        return 1
    else:
        result = 1
        for i in range(2, n+1):
            result *=i
        return result
    
def is_prime(n):
    """Check if n is a prime number"""
    if n <= 1:
        return False
    for i in range(2, int(n **0.5) + 1):
        if n % i == 0:
            return False
        return True
    
def fibonacci(n):
    """Return a list containing the first n fibonacci numbers. """
    if n <= 0:
        return []
    sequence = [0,1]
    while len(sequence) < n:
        sequence.append(sequence[-1] + sequence[-2])
    return sequence[:n]
    
        


        
    
