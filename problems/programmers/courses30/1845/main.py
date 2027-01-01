def solution(nums):
    answer = 0
    N = len(nums) // 2
    pokemons = dict()
    for x in nums:
        if pokemons.get(x):
            pokemons[x] += 1
        else:
            pokemons[x] = 1
    answer = min(N, len(pokemons))
    return answer