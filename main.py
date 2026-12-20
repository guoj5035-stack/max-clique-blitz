import os
import sys


def solve_one(n, adj):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    deg = [a.bit_count() for a in adj]
    if max(deg) == 0:
        return 1
    if min(deg) == n - 1:
        return n
    # Join decomposition: complement components sum exactly.
    full0 = (1 << n) - 1
    unseen = full0
    comps = []
    while unseen:
        b = unseen & -unseen
        comp = b
        frontier = b
        unseen ^= b
        while frontier:
            nb = 0
            f = frontier
            while f:
                bb = f & -f
                v = bb.bit_length() - 1
                nb |= full0 & ~adj[v] & ~comp
                f ^= bb
            nb &= unseen
            comp |= nb
            unseen &= ~nb
            frontier = nb
        comps.append(comp)
    if len(comps) > 1:
        total = 0
        for comp in comps:
            vs = [v for v in range(n) if comp >> v & 1]
            pos = {v: i for i, v in enumerate(vs)}
            sub = [0] * len(vs)
            for i, v in enumerate(vs):
                m = 0
                a = adj[v] & comp
                while a:
                    bb = a & -a
                    m |= 1 << pos[bb.bit_length() - 1]
                    a ^= bb
                sub[i] = m
            total += solve_one(len(vs), sub)
        return total
    # Relabel by decreasing degree: low bits are the heavy vertices.
    order = sorted(range(n), key=deg.__getitem__, reverse=True)
    pos = [0] * n
    for i, v in enumerate(order):
        pos[v] = i
    g = [0] * n
    for i, v in enumerate(order):
        m = 0
        a = adj[v]
        while a:
            b = a & -a
            m |= 1 << pos[b.bit_length() - 1]
            a ^= b
        g[i] = m
    deg = [a.bit_count() for a in g]

    # Degree-order greedy lower bound (multi-start tested slower overall:
    # the colouring bound does the heavy lifting).
    best = 1
    full = (1 << n) - 1
    cand = full
    size = 0
    while cand:
        b = cand & -cand
        v = b.bit_length() - 1
        size += 1
        cand &= g[v]
    if size > best:
        best = size

    # Peel vertices that cannot belong to a clique larger than best.
    alive = full
    changed = min(deg) < best
    while changed:
        changed = False
        c = alive
        while c:
            b = c & -c
            v = b.bit_length() - 1
            if (g[v] & alive).bit_count() < best:
                alive ^= b
                changed = True
            c ^= b
    if alive.bit_count() <= best:
        return best

    # Tomita MCQ: greedy colouring bound over bitmask candidate sets.
    sys.setrecursionlimit(10000)
    comp = [full ^ a for a in g]

    def expand(depth, cand):
        nonlocal best
        # Colour-sort cand: order[i] has colour colours[i], non-decreasing.
        order_v = []
        colours = []
        colour = 0
        rest = cand
        while rest:
            colour += 1
            q = rest
            while q:
                b = q & -q
                v = b.bit_length() - 1
                order_v.append(v)
                colours.append(colour)
                rest ^= b
                q ^= b
                q &= comp[v]
        for i in range(len(order_v) - 1, -1, -1):
            if depth + colours[i] <= best:
                return
            v = order_v[i]
            new_cand = cand & g[v]
            if new_cand:
                expand(depth + 1, new_cand)
            elif depth + 1 > best:
                best = depth + 1
            cand ^= 1 << v

    expand(0, alive)
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        data = sys.stdin.buffer.read()
        name = "stdin.in"
    nums = list(map(int, data.split()))
    out = []
    if nums:
        idx = 1
        for _ in range(max(0, nums[0])):
            if idx + 1 >= len(nums):
                break
            n = nums[idx]
            m = nums[idx + 1]
            idx += 2
            if n < 0:
                n = 0
            adj = [0] * n
            for _ in range(max(0, m)):
                if idx + 1 >= len(nums):
                    break
                u = nums[idx]
                v = nums[idx + 1]
                idx += 2
                if u != v and 0 <= u < n and 0 <= v < n:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            out.append(str(solve_one(n, adj)))
    text = "\n".join(out) + ("\n" if out else "")
    if names:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
