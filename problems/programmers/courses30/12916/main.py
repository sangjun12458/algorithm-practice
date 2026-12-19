def solution(s):
    answer = True
    ps = py = 0
    ps = s.count('p') + s.count('P')
    py = s.count('y') + s.count('Y')
    if ps != py:
        answer = False
    return answer