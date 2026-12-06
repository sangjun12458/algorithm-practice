def solution(n):
    answer = []
    x = n
    while x > 9:
        answer.append(x % 10)
        x //= 10
    answer.append(x)
    return answer