def prime_checker(num):
    for i in range(2,num//2+1):
        if num % i == 0:
            return "not prime"
        else:
            return "prime"
p = prime_checker(11)
print(p)