class Solution(object):
    def isUgly(self, n):
        l=[2,3,5]
        #n=abs(n)
        if n == 1:
            return True
        if n<=0:
            return False
        i=0
        while n>1:
            if n%l[i]==0:
                n=n/l[i]
            else:
                i+=1
            if i>=len(l):
                return False
        return True

        
        