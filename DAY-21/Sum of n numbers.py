# Sum of n numbers
def sum(n):
    while n ==1:
        return 1
    return n+sum(n-1)
print(sum(5))
print()


def sum(n):
    if n ==1:
        return 1
    return n + sum(n-1)
sum_of_natural_numbers = sum(5)
print(sum_of_natural_numbers)