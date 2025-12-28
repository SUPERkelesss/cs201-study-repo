class tele_trie:
    def __init__(self):
        self.trie = {0: [{}, False]}
        self.index = 0
    def insert(self, tele):
        p = 0
        for s_num in tele:
            i_num = int(s_num)
            if i_num not in self.trie[p][0]:
                self.index += 1
                self.trie[p][0][i_num] = self.index
            p = self.trie[p][0][i_num]
            if p not in self.trie:
                self.trie[p] = [{}, False]
        self.trie[p][1] = True
    def find_if_begin(self, tele):
        p = 0
        for s_num in tele:
            i_num = int(s_num)
            if i_num in self.trie[p][0]:
                p = self.trie[p][0][i_num]
                if self.trie[p][1]:
                    return TrueQ
            else:
                return False
        if self.trie[p]:
            return True
        return False

def find_if_same(tele_list):
    tmp_trie = tele_trie()
    for tele in tele_list:
        if tmp_trie.find_if_begin(tele):
            return True
        tmp_trie.insert(tele)
    return False

t = int(input())
for _ in range(t):
    n = int(input())
    tele_list = []
    for _ in range(n):
        tele_list.append(list(input()))
    if find_if_same(tele_list):
        print("NO")
    else:
        print("YES")