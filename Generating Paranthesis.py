def printbin(x):   #n is the number of pairs inside the main 2
        nums = []
        for i in range(x):
            nums.append(1)
            nums.append(0)
        result = []
        perms = []
        count = { n:0 for n in nums}    # Preparing hash map (num : count)
        for n in nums:
            count[n] += 1
        
        def dfs():
            # base case
            if len(nums) == len(perms):
                result.append(perms[:])
                
                return
            for n in count:
                if count[n] > 0:
                    perms.append(n)    
                    count[n] -= 1

                    dfs()

                    count[n] += 1
                    perms.pop()
        dfs()
        return result


def validPar(par):
        cash = 0
        for i in par:
            if cash < 0:
                return False
            if i == '(':
                cash += 1
            if i == ')':
                cash -= 1
         
        return cash == 0


def generateParenthesis( n):
        output = []
        cha =  ['(',')']
        for i in range(3):
            s = ''
            if i == 0:
                    s = s + (n*cha[0])
                    s = s + (n*cha[1])
                    output.append(s)

            if i == 2:
                for pair in range(n):
                    for thing in range(2):
                        s = s + cha[thing]
                if validPar(s) == True:
                    output.append(s)
            else:    
                   # Starting off with ( and ending with ) always
                perms = printbin(n-1)
                for pair in perms:
                    s = '('
                    if sum(pair) == (n-1):
                        for nums in pair:
                            s = s + cha[nums]
                    s += ")"
                    if  validPar(s) == True:
                        output.append(s)
        return list(set(output))


print(generateParenthesis(3))
