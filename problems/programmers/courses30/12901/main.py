def solution(a, b):
    answer = ''
    month = [0, 31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    day = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']
    s = 0
    for i in range(1, a):
        s += month[i]
    s += b
    answer = day[(4 + s) % 7]
    return answer