class Solution:
    def minMutation(self, startGene: str, endGene: str, bank) -> int:
        from collections import deque,defaultdict
        bank.append(startGene)
        bank_set = set(bank)
        graph = defaultdict(list)
        for gene in bank:
            bases = list(gene)
            for i in range(8):
                orig = bases[i]
                for base in 'ATCG':
                    if base != orig:
                        bases[i] = base
                        neighber = ''.join(bases)
                        if neighber in bank_set:
                            graph[gene].append(neighber)
                bases[i] = orig

        queue = deque([startGene])
        steps = 0
        visited = {startGene}
        while queue:
            length = len(queue)
            for _ in range(length):
                cur_gene = queue.popleft()
                if cur_gene == endGene:
                    return steps
                for next_gene in graph[cur_gene]:
                    if next_gene not in visited:
                        visited.add(next_gene)
                        queue.append(next_gene)
            steps += 1
        return -1

start ="AACCGGTT"
end ="AACCGGTA"
bank = ["AACCGGTA"]

print(Solution.minMutation(1,start,end,bank))