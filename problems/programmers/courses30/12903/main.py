def solution(s : str):
    answer = ''
    mid = len(s) // 2
    odd = len(s) % 2
    if odd:
        answer = s[mid]
    else:
        answer = s[mid-1:mid+1]
    return answer