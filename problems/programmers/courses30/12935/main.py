def solution(arr : list):
    answer = []
    x = min(arr)
    arr.remove(x)
    if arr:
        answer = arr
    else:
        answer.append(-1)
    return answer