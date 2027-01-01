def solution(nums):
    answer = 0
    pokemons = dict()
    for x in nums:
        if pokemons.get(x):
            pokemons[x] += 1
        else:
            pokemons[x] = 1
    answer = min(len(nums) // 2, len(pokemons))
    return answer