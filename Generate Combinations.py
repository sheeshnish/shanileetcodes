class Solution(object):
    def combine(self,n,k):

        mainlist = []
        result = []

        for i in range(1,n+1):
            mainlist.append(i)

        def backtrack(index,path):
            # base case
            if len(path) == k:
                result.append(path[::])
                return
            
            # first decision
            if index < len(mainlist):
                path.append(mainlist[index])
                backtrack(index + 1, path)
                
                # second decision
                path.pop()
                backtrack(index + 1, path)
        backtrack(0,[])
        return result
        
