def solution(num):
    answer = 0
    x = num
    while x > 1 and answer <= 500:
        answer += 1
        if x % 2:
            x = x * 3 + 1
        else:
            x //= 2
    if answer > 500:
        answer = -1
    return answer