from typing import Iterator


class Solution:
    def maxPrimes(self, n: int, s: int) -> list[int]:
        result = []
        result_sum = 0

        def get_prime(n: int) -> Iterator[int]:
            if 2 <= n:
                yield 2

            primes = [2]
            num = 3

            while num <= n:
                is_prime = False
                limit = int(num ** 0.5)

                for prime in primes:
                    if prime > limit:
                        is_prime = True
                        break

                    if num % prime == 0:
                        break
                else:
                    is_prime = True

                if is_prime:
                    primes.append(num)
                    yield num

                num += 2

        for prime in get_prime(n):
            if result_sum + prime > s:
                break

            result_sum += prime
            result.append(prime)

        return result
