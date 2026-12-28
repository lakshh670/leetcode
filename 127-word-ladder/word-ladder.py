class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        words=set(wordList)
        q=deque()
        q.append((beginWord,1))
        visit=set()
        visit.add(beginWord)
        while q:
            node,step=q.popleft()
            if node==endWord:
                return step
            for i in range(len(node)):
                for x in 'abcdefghijklmnopqrstuvwxyz':
                    neigh=node[:i]+x+node[i+1:]
                    if neigh in words and neigh not in visit:
                        visit.add(neigh)
                        if neigh==endWord:
                            return step+1
                        q.append((neigh,step+1))
        return 0
        