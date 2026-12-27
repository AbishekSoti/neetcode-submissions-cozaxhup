class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        small_list = []
        to_output = int()
        for i in range(0,len(tokens)):
            # logic to check number vs symbol.
            # If symbol
            a = tokens[i]
            if a in ["-","+","/","*"]:
                second_number = small_list.pop()
                first_number =small_list.pop()
                if a == "-" :
                    small_list.append(first_number-second_number)
                elif a == "+":
                    small_list.append(first_number+second_number)               
                elif a == "/":
                    small_list.append(int(first_number/second_number))             
                elif a == "*":
                    small_list.append(int(first_number)*int(second_number))
            else:
                small_list.append(int(tokens[i]))

        return small_list[0]