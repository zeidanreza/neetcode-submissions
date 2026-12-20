class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
       map1 = {}
       map2 = {}

       list1 = list(s)
       list2 = list(t)

       for i in list2:
        if map2.get(i) != None:
            map2[i] = map2.get(i) + 1
        else:
            map2[i] = 1
       
       for i in list1:
        if map1.get(i) != None:
            map1[i] = map1.get(i) + 1

        else: 
            map1[i] = 1
        
       return map1 == map2 

    
    

   

        

    

