class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for n in strs:
            encoded_string = encoded_string + str(len(n)) + "#" + n #make it str, seperate, at beginning

        return encoded_string

    def decode(self, s: str) -> List[str]:
        st = list(s)
        result = []
        i = 0

        while i < len(st): #run through all the characters in the string
            j = i 
            while st[j] != "#":
                j += 1

            length = int(s[i:j]) #index of the numbers, then find the actual length

            word = s[j+1:j+1+length] #making sure to use s so its a string
            result.append(word)
            i = j + 1 + length #next one starts at the end of the current word

        return result

            
        

#i understood the problem wrong, thinking that spaces couldn't be included in the strings. instead, the rule is to include the length of the string in the encoded string
