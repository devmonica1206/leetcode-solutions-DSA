class Solution:
    def pivotInteger(self, n: int) -> int:


        new_list =[]
        for i in range(n):
            new_list.append(i+1)
        # print(new_list)

        left_sum = [0] * len(new_list)
        right_sum = [0] * len(new_list)
        running_sum = 0
        final_output = 0

        for i in range(len(new_list)):
            left_sum[i] = left_sum[i-1] + new_list[i]
        # print(left_sum)

        for j in range(len(new_list)-1, -1, -1):
            right_sum[j] = running_sum + new_list[j]
            running_sum += new_list[j]
        # print(right_sum)

        for k in range(len(new_list)):
            if left_sum[k] == right_sum[k]:
                final_output = new_list[k]
                break
            else:
                final_output = -1
        return final_output
