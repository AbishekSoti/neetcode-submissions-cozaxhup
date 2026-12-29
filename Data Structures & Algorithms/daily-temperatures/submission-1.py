class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        final_position = len(temperatures)
        new_list = [0] * final_position
        working_stack = []
        for i in range(0, final_position):
            # Compare it forward, and keep note of future value.
            current_position = i
            popped_position = i
            while True:

                if len(working_stack) == 0:
                    working_stack.append(i)
                    break
                if temperatures[working_stack[-1]] >= temperatures[i]: # pusing
                    working_stack.append(i)
                    break
                elif temperatures[working_stack[-1]] < temperatures[i]: # popping 
                    # Calculate the days based on position.
                    position = working_stack.pop()
                    time_waited = i - position
                    new_list[position] = time_waited

        return new_list