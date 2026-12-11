
def find(parent, x):
    # 1. 루트 찾기
    root = x
    while parent[root] != root:
        root = parent[root]

    # 2. 경로 압축
    while parent[x] != root:
        nxt = parent[x]
        parent[x] = root
        x = nxt

    return root


def union(parent, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra != rb:
        parent[rb] = ra


def main():
    n, m = map(int, input().split())

    parents = list(range(n+1))

    for _ in range(m):
        c, a, b = map(int, input().split())

        if a == b:
            if c == 1:
                print("YES")
            continue

        if c == 0:
            union(parents, a, b)

        elif c == 1:
            if find(parents, a) == find(parents, b):
                print("YES")
            else:
                print("NO")


if __name__ == '__main__':
    main()