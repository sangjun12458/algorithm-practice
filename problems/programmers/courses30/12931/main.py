def solution(n):
    answer = 0
    x = n
    while x > 0:
        answer += x % 10
        x //= 10
    return answer