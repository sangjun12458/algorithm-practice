def solution(nums):
    answer = 0
    N = len(nums) // 2
    pokemons = dict()
    for x in nums:
        if pokemons.get(x):
            pokemons[x] += 1
        else:
            pokemons[x] = 1
    arr = []
    for v in pokemons.values():
        arr.append(v)
    arr.sort()
    cnt = 0
    k = len(arr)
    t = 1
    while cnt < N:
        cnt += k
        k -= arr.count(t)
        t += 1
    answer = cnt
    return answer