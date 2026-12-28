class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        lsmall = []

        for i in asteroids:
            while True:
                # No collision possible
                if not lsmall or i > 0 or lsmall[-1] < 0:
                    lsmall.append(i)
                    break

                # Top is smaller: destroy it and continue checking
                elif lsmall[-1] < abs(i):
                    lsmall.pop()

                # Equal sizes: destroy both
                elif lsmall[-1] == abs(i):
                    lsmall.pop()
                    break

                # Top is larger: discard incoming asteroid
                else:
                    break

        return lsmall