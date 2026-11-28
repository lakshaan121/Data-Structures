class Solution:
    def digitSum(self, s: str, k: int) -> str:
        
        while len(s)>k:
            list1=[]
            for i in range(0,len(s),k):
                chunk=s[i:i+k]
                list1.append(chunk)
            s=""
            for i in list1:
                s+=str(sum(list(map(int, i))))
            print(s)
        return s

