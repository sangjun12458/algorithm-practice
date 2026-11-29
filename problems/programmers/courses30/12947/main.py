def solution(x):
    answer = True
    s = 0
    xx = x
    while xx > 0:
        s += xx % 10
        xx = xx // 10
    if x % s:
        answer = False
    return answer