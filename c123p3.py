class pair():
    def twosum(self,nums,target):
        dics={}

        for i,num in enumerate(nums):
            print(dics)
            if target-num in dics:
                return (dics[target-num],i)
            dics[num]=i

value=int(input("enter number: "))
print("index1=%d,index2=%d" % pair().twosum((10,20,30,40,50,60,70),value))
