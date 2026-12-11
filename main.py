# Minimum Spanning Tree solver (Kruskal + union-find).
# Reads the single graph in /input/<id>.in and writes the MST total
# weight (or -1 when disconnected) to /output/<id>.out.
# Python 3.13, standard library only, no network, no stdin/stdout.
import os


def main():
    name = os.listdir('/input')[0]
    nums = list(map(int, open('/input/' + name, 'rb').read().split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        ans = '0'
    else:
        # Edges as (weight, u, v); loops (u == v) can never join the tree.
        edges = [(nums[i + 2], nums[i], nums[i + 1])
                 for i in range(2, 2 + 3 * m, 3) if nums[i] != nums[i + 1]]
        edges.sort()
        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for w, u, v in edges:
            while par[u] != u:  # find root of u, path halving
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            while par[v] != v:  # find root of v, path halving
                par[v] = par[par[v]]
                v = par[v]
            if ru != v:
                if sz[ru] < sz[v]:
                    ru, v = v, ru
                par[v] = ru
                sz[ru] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break
        ans = str(total) if taken == need else '-1'
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write(ans + '\n')


main()
