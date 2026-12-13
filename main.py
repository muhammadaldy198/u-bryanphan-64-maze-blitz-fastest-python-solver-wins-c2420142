import os
from pathlib import Path

TO_OPEN = bytes(0 if i == 35 else 1 for i in range(256))
TO_BINNL = bytes(48 if i in (35, 10) else 49 for i in range(256))
CAP = 300

def restart_flat(raw, R, C, si, ei):
    W = C + 2
    og = bytearray(W * (R + 2))
    rows = raw.split(b"\n")
    for r in range(R):
        base = (r + 1) * W + 1
        og[base:base + C] = rows[r].translate(TO_OPEN)
    rs, cs = divmod(si, C + 1); re_, ce = divmod(ei, C + 1)
    start = (rs + 1) * W + 1 + cs; goal = (re_ + 1) * W + 1 + ce
    vis = bytearray(len(og)); vis[start] = 1
    q = [start]; head = 0; depth = 0
    while head < len(q):
        end = len(q); depth += 1
        while head < end:
            cur = q[head]; head += 1
            for nb in (cur - W, cur + W, cur - 1, cur + 1):
                if og[nb] and not vis[nb]:
                    if nb == goal: return depth
                    vis[nb] = 1; q.append(nb)
    return -1

def degree2_mask(mask, W2):
    a = (mask << 1) & mask; b = (mask >> 1) & mask; c = (mask << W2) & mask; d = (mask >> W2) & mask
    xs = (a, b, c, d); m = 0
    for i in range(4):
        for j in range(i + 1, 4):
            o = 0
            for k in range(4):
                if k != i and k != j: o |= xs[k]
            m |= xs[i] & xs[j] & ~o
    return m & mask

def solve_one(data, pos):
    # ponytail: avail-xor bitset BFS; whole-block translate+int build (one C pass, no per-row loop)
    nl = data.index(b"\n", pos); sp = data.index(b" ", pos, nl)
    R = int(data[pos:sp]); C = int(data[sp + 1:nl]); pos = nl + 1
    W2 = C + 1; rawlen = R * W2
    raw = data[pos:pos + rawlen]; pos += rawlen
    s_ascii = raw.translate(TO_BINNL) + b"0" * W2
    mask = int(s_ascii, 2)
    L = len(s_ascii)
    si = raw.find(b"S"); ei = raw.find(b"E")
    sbit = 1 << (L - 1 - si); ebit = 1 << (L - 1 - ei)
    big = R * C >= 4000 and mask.bit_count() * 20 <= 11 * R * C  # density gate: corridor switch only pays on sparse grids
    deg2 = degree2_mask(mask, W2) if big else 0
    front = sbit; avail = mask ^ sbit; d = 0; ans = -1; streak = 0
    while front:
        d += 1
        front = (((front << 1) | (front >> 1) | (front << W2) | (front >> W2)) & avail)
        if front & ebit:
            ans = d; break
        if not front:
            ans = -1; break
        avail ^= front
        if big and d >= 20:
            if not (front & ~deg2): streak += 1
            else: streak = 0
        if d >= CAP or (big and streak >= 16):
            ans = restart_flat(raw, R, C, si, ei)
            break
    return ans, pos

def solve(data):
    nl = data.index(b"\n")
    t = int(data[:nl]); pos = nl + 1
    out = []
    for _ in range(t):
        ans, pos = solve_one(data, pos)
        out.append(str(ans))
    return "\n".join(out) + "\n"

def main():
    inp = Path(os.environ.get("MAKEFUN_INPUT_DIR") or "/input")
    outd = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    f = next(inp.glob("*.in"))
    outd.mkdir(parents=True, exist_ok=True)
    (outd / (f.stem + ".out")).write_bytes(solve(f.read_bytes()).encode())

if __name__ == "__main__":
    main()
