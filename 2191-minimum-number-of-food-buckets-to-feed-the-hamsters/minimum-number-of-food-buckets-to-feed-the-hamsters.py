class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        if len(hamsters)==1 and hamsters[0]=='H':
            return -1
        elif len(hamsters)==1 and  hamsters[0]=='.':
            return 0
        for i in range(len(hamsters)):
            if hamsters[i]=='H' and i>0 and i<len(hamsters)-1 and (hamsters[i-1]!='.' and hamsters[i+1]!='.'):
                return -1
            elif hamsters[i]=='H' and i==0:
                if hamsters[i+1]!='.':
                    return -1
            elif  hamsters[i]=='H' and i==len(hamsters)-1:
                if hamsters[i-1]!='.':
                    return -1
        count=0
        hamsters1=list(hamsters)
        for i in range(len(hamsters1)):
            if hamsters1[i]=='H' and i>0 and i<len(hamsters1)-1:
                if hamsters1[i-1]=='f' or hamsters1[i+1]=='f':
                    continue
                if hamsters1[i+1]=='.':
                    hamsters1[i+1]='f'
                    count+=1
                elif hamsters1[i-1]=='.':
                    hamsters1[i-1]='f'
                    count+=1
            elif hamsters1[i]=='H' and i==0:
                hamsters1[i+1]='f'
                count+=1
            elif hamsters1[i]=='H' and i==len(hamsters1)-1:
                if hamsters1[i-1]!='f':
                    hamsters1[i-1]='f'
                    count+=1
                
        return count
            
        