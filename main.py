"""Shortest Path Blitz: fastest exact single-source shortest path solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
One Dijkstra run per distinct query source, stopping as soon as every
target of that source is settled; duplicate (source, target) pairs are
answered once. Exact Python integers throughout (paths can pass 2**53).
Standard library only.
"""

import os
from heapq import heappop, heappush


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    maxw = 0
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))
        if w > maxw:
            maxw = w

    # Group queries by source; within a source, by target (duplicates share
    # one answer). s == t is 0 by definition, answered immediately.
    ans = [-1] * q
    bysrc = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            ans[qi] = 0
        else:
            d = bysrc.get(s)
            if d is None:
                bysrc[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    if m and bysrc:
        # Stamp arrays: one distance / target-marker array shared by all
        # sources, so a new source costs O(reach), never O(N) clearing.
        dist = [0] * n
        seen = [0] * n
        tmark = [0] * n
        mark = 0
        pop = heappop
        push = heappush

        if maxw == 0:
            # Every edge weighs 0: distances are 0 for reachable targets.
            for s, tdict in bysrc.items():
                mark += 1
                for t in tdict:
                    tmark[t] = mark
                remaining = len(tdict)
                stack = [s]
                seen[s] = mark
                while stack:
                    u = stack.pop()
                    if tmark[u] == mark:
                        for qi in tdict[u]:
                            ans[qi] = 0
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, _w in adj[u]:
                        if seen[v] != mark:
                            seen[v] = mark
                            stack.append(v)
        elif maxw <= 2:
            # Tiny integer weights: Dial's bucket queue. Distances are
            # extracted in nondecreasing order from buckets keyed by exact
            # distance, so every bucket pop is final -- the same guarantee
            # as Dijkstra, with O(1) bucket pushes instead of heap pushes.
            # Max distance is at most 2 * (N - 1), so the scan stays short.
            for s, tdict in bysrc.items():
                mark += 1
                for t in tdict:
                    tmark[t] = mark
                remaining = len(tdict)
                buckets = {0: [s]}
                dist[s] = 0
                seen[s] = mark
                cur = 0
                while buckets:
                    b = buckets.get(cur)
                    if b is None:
                        cur += 1
                        continue
                    u = b.pop()
                    if not b:
                        del buckets[cur]
                    if cur != dist[u]:
                        continue
                    if tmark[u] == mark:
                        for qi in tdict[u]:
                            ans[qi] = cur
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = cur + w
                        if seen[v] != mark or nd < dist[v]:
                            dist[v] = nd
                            seen[v] = mark
                            bl = buckets.get(nd)
                            if bl is None:
                                buckets[nd] = [v]
                            else:
                                bl.append(v)
        else:
            for s, tdict in bysrc.items():
                mark += 1
                for t in tdict:
                    tmark[t] = mark
                remaining = len(tdict)
                heap = [(0, s)]
                dist[s] = 0
                seen[s] = mark
                while heap:
                    d, u = pop(heap)
                    if d != dist[u]:
                        continue
                    if tmark[u] == mark:
                        for qi in tdict[u]:
                            ans[qi] = d
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = d + w
                        if seen[v] != mark or nd < dist[v]:
                            dist[v] = nd
                            seen[v] = mark
                            push(heap, (nd, v))

    out = "\n".join(map(str, ans)) + "\n"
    os.makedirs("/output", exist_ok=True)
    outname = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + outname, "w") as f:
        f.write(out)


main()
