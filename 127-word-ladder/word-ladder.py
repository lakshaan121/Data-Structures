from collections import deque

class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        visited = set()
        visited.add(beginWord)

        if endWord not in wordList:
            return 0

        wordList = wordList + [beginWord]
        graph = {}

        for word in wordList:
            graph[word] = []

            for word2 in wordList:
                count = 0

                if word == word2:
                    continue

                for i in range(len(word2)):
                    if word[i] != word2[i]:
                        count += 1

                    if count >= 2:
                        break

                if count == 1:
                    graph[word].append(word2)

        queue = deque()
        queue.append((beginWord, 1))

        while queue:
            node, distance = queue.popleft()

            if node == endWord:
                return distance

            for neighbour in graph[node]:
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, distance + 1))

        return 0