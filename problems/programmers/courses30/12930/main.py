def solution(s):
    answer = ''
    idx = 0
    for c in s:
        if c == ' ':
            idx = 0
        else:    
            if idx % 2:
                c = c.lower()
            else:
                c = c.upper()
            idx += 1
        answer += c
    return answer