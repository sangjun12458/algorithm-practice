def solution(s):
    answer = ''
    arr = []
    for c in s:
        arr.append(c)
    arr.sort(reverse=True)
    for c in arr:
        answer += c
    return answer