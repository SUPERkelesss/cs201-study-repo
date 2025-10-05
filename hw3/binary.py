class Solution:
    def findOcurrences(self, text: str, first: str, second: str) -> list[str]:
        string = text.split(" ")
        i = 0
        result = []
        while i<len(string)-3:
            if string[i] == first:
                if string[i+1] == second:
                    result.append(string[i+2])
                    i +=1
                else:
                    i+=1
            else:
                i +=1
        
        return result

text = "alice is a good girl she is a good student"
first = "a"
second = "good"
solution = Solution()
print(solution.findOcurrences(text, first, second))