def group_anagrams(strs):
    # Write your code here
    anagrams= {}
    for s in strs:
        key = ''.join(sorted(s))
        if key in anagrams:
            anagrams[key].add(s)
        else:
            anagrams[key] = {s}
    print(anagrams.keys())
    return list((anagrams.values()))

# Example usage:
a=["eat", "tea", "tan", "ate", "nat", "bat"]
print(group_anagrams(a))
