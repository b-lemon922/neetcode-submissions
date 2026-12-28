class Solution:
    def calPoints(self, operations: List[str]) -> int:
        
        length = len(operations)
        record = []
        total = 0
        i = 0

        while i < length:
            if operations[i] == '+':
                two_before = int(record[-2])
                one_before = int(record[-1])
                record.append(two_before + one_before)
                i += 1

            elif operations[i] == 'C':
                record.pop()
                i += 1

            elif operations[i] == 'D':
                one_before = int(record[-1])
                record.append(2 * one_before)
                i += 1

            else:
                record.append(int(operations[i]))
                i += 1

        for i in range(len(record)):
            total += int(record[i])

        return total
