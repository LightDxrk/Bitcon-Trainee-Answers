def sum_50fibonacci(n=50, a=0, b=1):
    if n == 0:
        return 0

    return a + sum_50fibonacci(n - 1, b, a + b)


print(sum_50fibonacci())
"""
Output:20365011073
"""