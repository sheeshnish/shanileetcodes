def addDigits( num):

        while True:
            sum1 = 0
            for num in str(num):
                sum1 += int(num)
                print(num,sum1)
            num = sum1
            if sum1 < 10:
                print(sum1,'finally')
                return sum1

print(addDigits(347889999995675858778534533576584634534645756857845645745798978))
