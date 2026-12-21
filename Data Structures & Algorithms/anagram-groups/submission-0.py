#key idea: tuples can be keys, which is useful because you can use counts of certain aspects and sort based on that
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #idea: make word into lists of letters, then add to hashmap after checking it the lists match elements
        #return all of the buckets

        words = defaultdict(list) #handing the dictionary a blueprint function, prevents having to check if key is already in the map and instead creates new one if not already existing
        for string in strs:
            count = [0] * 26 #array with number of letters
            for char in string: 
                count[ord(char) - ord('a')] += 1 #the alphabet starts at 97, so this places a at 0 and so on.
            
            words[tuple(count)].append(string)

            

            



        return list(words.values())
        