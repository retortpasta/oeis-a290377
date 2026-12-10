"""Integer certificate and direct vertex-subset check for OEIS A290377."""
from itertools import permutations


def determinant(r):
    """det(I-M_r) by the Leibniz formula, ascending coefficient arrays."""
    h = 2*r + 1
    d = [0]*(1 + h*(h+1)//2)
    for p in permutations(range(1, h+1)):
        inversions = sum(x > y for i, x in enumerate(p) for y in p[i+1:])
        term = {0: (-1)**inversions}
        for i, j in enumerate(p, 1):
            nxt = term.copy() if i == j else {}
            if i+j >= h+1:
                for k, a in term.items():
                    nxt[k+j] = nxt.get(k+j, 0) - a
            term = nxt
        for k, a in term.items():
            d[k] += a
    return d


def gcd_degrees(f, g, p):
    """Polynomial Euclidean algorithm over F_p."""
    def trim(a):
        while a and a[-1] % p == 0:
            a.pop()
        return a
    f, g = trim(f[:]), trim(g[:])
    degrees = [len(f)-1]
    while g:
        degrees.append(len(g)-1)
        while len(f) >= len(g):
            q = f[-1]*pow(g[-1], -1, p) % p
            for j, c in enumerate(reversed(g)):
                f[-j-1] = (f[-j-1] - q*c) % p
            trim(f)
        f, g = g, f
    return degrees


def direct(n):
    """Construct two polygons and the cross edges. Try every vertex subset."""
    graph = [{i} for i in range(2*n)]
    for i in range(n):
        j = (i+1) % n
        for u, v in [(i, j), (i+n, j+n), (i, i+n), (j, i+n)]:
            graph[u].add(v)
            graph[v].add(u)
    closed = [sum(1 << j for j in adj) for adj in graph]
    total = 0
    for subset in range(1 << (2*n)):
        essential = 0
        for mask in closed:
            covering = mask & subset
            if not covering:
                break
            if covering & (covering-1) == 0:
                essential |= covering
        else:
            total += essential == subset
    return total


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O")
    D = determinant(2)
    assert D == [1, 0, 0, -1, -1, -1, -2, -1, 0, 2, 2, 0, 1, 0, 0, -1]
    prod = [0]*(2*len(D)-1)
    for i, x in enumerate(D):
        for j, y in enumerate(D):
            prod[i+j] += x*y*(-1)**j
    assert not any(prod[1::2])
    Q = prod[::2]
    assert Q == [1, 0, -2, -5, -1, 5, 8, -1, -6, -10, 2, 2, 5, 0, 0, -1]
    P = [-i*c for i, c in enumerate(Q)]
    assert P == [0, 0, 4, 15, 4, -25, -48, 7, 48, 90, -20, -22, -60, 0, 0, 15]
    degrees = gcd_degrees(Q, [-c for c in P[1:]], 3)
    assert degrees[-1] == 0
    a = []
    for n in range(17):
        a.append((P[n] if n < len(P) else 0)
                 - sum(Q[i]*a[n-i] for i in range(1, min(n+1, len(Q)))))
    assert a[2:9] == [direct(n) for n in range(2, 9)]
    print("Euclidean degrees mod 3:", degrees)
    print("A290377 verified: order 15, direct counts n=2..8:", a[2:9])
