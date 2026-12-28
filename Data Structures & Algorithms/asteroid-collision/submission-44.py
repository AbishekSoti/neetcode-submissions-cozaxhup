class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        smaller_list = []
        has_positive_number = 0 
        negative_asteroid_survives = True    
        #[2,-2,-1]
        # loop 1 = [2], postive nubmer = 1
        # loop 2 = [], positive number = 0
        # Loop 3 = [-1], positive nubmer = 0
        for a in asteroids:
            if a>0: # Its positive add to list
                smaller_list.append(a)
                has_positive_number +=1

            else: # its negative, compare against list.
                negative_asteroid_survives = True

                while negative_asteroid_survives == True and has_positive_number>=1:
                    positive_number = smaller_list[-1]
                    c = a * -1
                    if c == positive_number: # both equal
                        smaller_list.pop()
                        has_positive_number -=1
                        negative_asteroid_survives = False

                    elif c <positive_number: # Negative smaller
                        negative_asteroid_survives = False
                    else: # Negative bigger
                        smaller_list.pop()
                        has_positive_number -=1
                        negative_asteroid_survives = True  
                    
                if negative_asteroid_survives:
                    smaller_list.append(a)

        return smaller_list

