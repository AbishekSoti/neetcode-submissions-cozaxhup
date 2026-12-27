class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        small_list = []
        for a in tokens:
            # logic to check number vs symbol.
            # If symbol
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
                    small_list.append(first_number*second_number)   
            else:
                small_list.append(int(a))

        return small_list[0]