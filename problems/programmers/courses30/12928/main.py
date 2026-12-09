def solution(n):
    answer = 0
    x = 1
    while x**2 < n:
        if n % x == 0:
            answer += x + n // x
        x += 1
    if x**2 == n:
        answer += x
    return answer