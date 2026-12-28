class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        lsmall = []

        for i in asteroids:
            if len(lsmall) == 0 or i>0 or lsmall[-1]<0:
                lsmall.append(i)
            else:

                while lsmall and lsmall[-1]<abs(i) and lsmall[-1]>0:
                    lsmall.pop()

                if not lsmall or lsmall[-1] < 0:
                    lsmall.append(i)

                elif lsmall[-1] == abs(i):
                    lsmall.pop()

        return lsmall
                

