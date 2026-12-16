class Solution:
    def isValid(self, s: str) -> bool:
        if len(s)%2!=0:
            return False
        pairs={
            '}':'{',
            ']':'[',
            ')':'(' 
            }           
        stk=[]
        for k in s:
            if k in pairs.values():
                stk.append(k)
            elif k in pairs:
                if len(stk)==0 or pairs[k]!=stk[-1]:
                    return False
                elif pairs[k]==stk[-1]:
                    stk.pop()
        return len(stk)==0 