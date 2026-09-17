from collections import deque


class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        if amount == 0:
            return 0

        queue = deque([(0, 0)])  # summa, coin_counter
        visited = set()

        while queue:
            summa, iteration = queue.popleft()

            for i in range(len(coins)):
                next_coin = coins[i]
                next_sum = summa + next_coin

                if next_sum == amount:
                    return iteration + 1
                elif next_sum < amount and next_sum not in visited:
                    queue.append((next_sum, iteration + 1))
                    visited.add(next_sum)

        return -1
