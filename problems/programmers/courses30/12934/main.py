def solution(n):
    answer = 0
    x = 0
    while x**2 < n:
        x += 1
    if x**2 == n:
        answer = (x+1)**2
    else:
        answer = -1
    return answer