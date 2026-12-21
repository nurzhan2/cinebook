class Solution:
    def get_next(stack : list[int] , value , l , r):
        mid = (l + r)/2
        if l == r : 
            return l if stack[l] > value else None
        if stack[mid] > value:
            return Solution.get_next(stack , value , l , mid + 1)
        else: return Solution.get_next(stack , value , mid , r)
        
    def dailyTemperatures(self, temperatures = [73,74,75,71,69,72,76,73] ) -> list[int]:
        stack = []
        for i in range(len(temperatures) -1 , -1 , -1):
            if Solution.get_next(stack , temperatures[i] , 0 , len(stack) -1) == None :
                stack.append(value)
        


if __name__ == "__main__":
    s = Solution
    print(s.dailyTemperatures(s ))
    