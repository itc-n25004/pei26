def odd(n):
    return n if n % 2 == 1 else 0


num = list(range(1, 22))


result = sum(list(map(odd, num)))
print(result)
