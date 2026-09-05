from collections import deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        wordList.append(beginWord)
        edges = {i: set() for i in range(len(wordList))}

        for i in range(len(wordList)):
            node = wordList[i]

            for j in range(i + 1, len(wordList)):
                node_to_check = wordList[j]
                mismatch = False

                for k in range(len(node)):
                    if node[k] != node_to_check[k]:
                        if mismatch:
                            break

                        mismatch = True
                else:
                    edges[i].add(j)
                    edges[j].add(i)

        queue = deque([len(wordList) - 1])
        pre_queue = deque([])
        visited = set()
        depth = 1

        while queue:
            node = queue.popleft()

            if node not in visited:
                visited.add(node)

                if wordList[node] == endWord:
                    return depth

                for neighbor in edges[node]:
                    pre_queue.append(neighbor)

            if not queue:
                depth += 1
                for _ in range(len(pre_queue)):
                    queue.append(pre_queue.popleft())

        return 0
