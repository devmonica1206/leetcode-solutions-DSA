class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        sums_list = []
        final_sums = []
        odd_sum = []

        for i in range(len(arr)):
            for j in range(i + 1, len(arr) + 1):
                sums_list.append(arr[i:j])
        # print(sums_list)

        for j in sums_list:
            if len(j) % 2 != 0:
                final_sums.append(j)
        # print(final_sums)

        for k in final_sums:
            odd_sum.append(sum(k))
        return sum(odd_sum)
