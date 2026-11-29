class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        for i in operations:

            if i =="+":
                last_num = record.pop()
                secondlast_num = record.pop()
                added = last_num+secondlast_num
                record.append(secondlast_num)
                record.append(last_num)
                record.append(added)
            elif i == "D":
                if len(record)>0:

                    record.append(record[-1] *2)
            elif i == "C":
                record.pop()
            else:
                j = int(i)
                record.append(j)
            # print(record)
        return sum(record)