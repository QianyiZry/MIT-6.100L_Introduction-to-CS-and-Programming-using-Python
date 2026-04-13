def bisection_root(x):
    epsilon = 0.01
    low = 0
    high = x
    guess = (low + high) / 2
    while(abs(guess * guess - x) >= epsilon):
        if guess * guess < x:
            low = guess
        else:
            high = guess
        guess = (low + high) / 2
    return guess
    
def count_nums_with_sqrt_close_to(n, epsilon):
    """ n is an int > 2 
        epsilon is a positive number < 1
    Returns how many integers have a square root within epsilon of n """
    count = 0
    for i in range((n + 1) ** 2):
        if abs(bisection_root(i) - n) < epsilon:
            count += 1
    return count

print(count_nums_with_sqrt_close_to(10, 0.1))
