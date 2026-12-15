def solution(n):
    answer = 0
    primes = []
    for x in range(2, n+1):
        isPrime = True
        for y in primes:
            if x % y == 0:
                isPrime = False
                break
            if y * y > x:
                break
        if isPrime:
            primes.append(x)
    answer = len(primes)
    return answer