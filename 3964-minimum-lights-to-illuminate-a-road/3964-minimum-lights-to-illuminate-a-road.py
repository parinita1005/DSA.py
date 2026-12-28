class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n
        for i in range(0,n):
            if lights[i]>0:
                L = max(0,i-lights[i])
                R = min(n-1,i+lights[i])

                diff[L]+=1
                if (R+1<n):
                    diff[R+1]-=1
        cumSum = 0
        result = 0

        for i in range(0,n):
            cumSum+=diff[i]

            if (cumSum ==  0):
                result+=1

                cumSum +=1

                R = min(n-1,i+2)
                if (R+1<n):
                    diff[R+1]-=1
        return result


        