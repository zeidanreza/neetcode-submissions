class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #initial: placing each element into a hashmap and adding one to the key every time it is seen, then returning the top 2 highest value keys
        seen = defaultdict(int)
        for n in nums: 
            if n in seen:
                seen[n] = seen[n] + 1

            else:
                seen[n] = 1

        #my first intuition was wrong because i was going to return the top 2 values, not the the keys that go with them
        return sorted(seen.keys(), key = seen.get, reverse=True)[:k]
