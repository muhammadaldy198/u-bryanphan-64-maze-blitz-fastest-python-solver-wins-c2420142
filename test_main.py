import random
from collections import deque

from main import solve


def oracle(maze):
    R, C = len(maze), len(maze[0])
    s = e = -1
    for r in range(R):
        for c in range(C):
            if maze[r][c] == "S":
                s = (r, c)
            elif maze[r][c] == "E":
                e = (r, c)
    dist = {s: 0}
    q = deque([s])
    while q:
        r, c = q.popleft()
        if (r, c) == e:
            return dist[(r, c)]
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < R and 0 <= nc < C and maze[nr][nc] != "#" and (nr, nc) not in dist:
                dist[(nr, nc)] = dist[(r, c)] + 1
                q.append((nr, nc))
    return -1


def to_data(mazes):
    lines = [str(len(mazes))]
    for m in mazes:
        lines.append(f"{len(m)} {len(m[0])}")
        lines.extend(m)
    return ("\n".join(lines) + "\n").encode()


def run_tests():
    # public sample: answers 8 and -1
    sample = [b"S.#..", b"..#..", b".#..E", b"....."] , None
    mazes = [["S.#..", "..#..", ".#..E", "....."], ["S#E", "###", "..."]]
    assert solve(to_data(mazes)) == "8\n-1\n"

    edges = [
        ["SE", ".."], ["S#", "#E"], ["S.", ".E"], ["E.", "S."],
        ["S#E", "###", "..."],
        ["S" + "." * 118 + "E", "#" * 120],
        ["S#"] + [".#"] * 118 + ["E#"],
    ]
    data = to_data(edges)
    exp = "".join(str(oracle(m)) + "\n" for m in edges)
    assert solve(data) == exp, (solve(data), exp)

    rng = random.Random(20261213)
    for _ in range(400):
        R, C = rng.randint(2, 14), rng.randint(2, 14)
        cells = [(r, c) for r in range(R) for c in range(C)]
        s, e = rng.sample(cells, 2)
        p = rng.choice([0.0, 0.2, 0.35, 0.5, 0.65])
        m = []
        for r in range(R):
            row = []
            for c in range(C):
                if (r, c) == s:
                    row.append("S")
                elif (r, c) == e:
                    row.append("E")
                elif rng.random() < p:
                    row.append("#")
                else:
                    row.append(".")
            m.append("".join(row))
        got = solve(to_data([m])).strip()
        assert got == str(oracle(m)), (m, got, oracle(m))
    print("ALL TESTS PASS")


if __name__ == "__main__":
    run_tests()
