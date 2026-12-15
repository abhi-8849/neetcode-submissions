class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = {}
        for word in words:
            for c in word:
                adj[c] = set()

        indegree = {}
        for c in adj:
            indegree[c] = 0

        for w1,w2 in zip(words, words[1:]):
            if len(w1) > len(w2) and w1.startswith(w2):
                return ""
            
            for a,b in zip(w1,w2):
                if a != b:
                    if b not in adj[a]:
                        adj[a].add(b)
                        indegree[b] += 1
                    break

        q = deque()
        for c in indegree:
            if indegree[c] == 0:
                q.append(c)

        res = []
        while q:
            c = q.popleft()
            res.append(c)

            for nei in adj[c]:
                indegree[nei] -= 1
                if indegree[nei] == 0:
                    q.append(nei)
        
        return "".join(res) if len(adj) == len(res) else ""