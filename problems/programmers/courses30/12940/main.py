def solution(n, m):
    import math
    answer = []
    gcd = math.gcd(n, m)
    answer.append(gcd)
    answer.append(n * m // gcd)
    return answer