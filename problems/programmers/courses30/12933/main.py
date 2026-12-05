def solution(n):
    answer = 0
    x = n
    arr = []
    while x > 9:
        arr.append(x % 10)
        x //= 10
    arr.append(x)
    arr.sort(reverse=True)
    for a in arr:
        answer = answer * 10 + a
    return answer