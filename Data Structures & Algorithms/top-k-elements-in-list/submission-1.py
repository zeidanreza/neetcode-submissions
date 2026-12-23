class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #initial: placing each element into a hashmap and adding one to the key every time it is seen, then returning the top 2 highest value keys
        # seen = defaultdict(int)
        # for n in nums: 
        #     if n in seen:
        #         seen[n] = seen[n] + 1

        #     else:
        #         seen[n] = 1

        #my first intuition was wrong because i was going to return the top 2 values, not the the keys that go with them
        # return sorted(seen.keys(), key = seen.get, reverse=True)[:k]


        #at first, i used the sort metho to run through the values, converted them to keys and then sliced the top k elements off. however, this was a O(nlog n) complexity.

        seen = defaultdict(int)
        for n in nums: 
            if n in seen:
                seen[n] = seen[n] + 1

            else:
                seen[n] = 1

        buckets = [] #new strat: create empty lists for every possible count
        for i in range(len(nums) + 1):
            buckets.append([])

        for n, count in seen.items(): #forgot this step, make sure to actually fill up the buckets
            buckets[count].append(n)

        result = [] #this is the list we will be returning

        for i in range(len(buckets) - 1, 0, -1): #len(buckets) - 1 so 
            for n in buckets[i]:
                result.append(n)
                if len(result) == k:
                    return result

        #the overall thing that i learned was that in order to reduce time, i created a seperate list where the indexes were the counts, and there were numbers inside there.
            


