class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        temp=temperatures
        stack=[]
        days=[0]*len(temp)
        for i in range(len(temp)):
            while stack and temp[stack[-1]]<temp[i]:
                ind=stack.pop()
                days[ind]=i-ind
            stack.append(i)    
        return days               
