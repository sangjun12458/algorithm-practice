def solution(s):
    answer = True
    if len(s) not in [4, 6]:
        answer = False
    if not s.isdigit():
        answer = False
    return answer