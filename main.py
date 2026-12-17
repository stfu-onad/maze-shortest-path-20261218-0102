import os

# '#' and the newline -> '0', '.', 'S', 'E' -> '1': the whole maze then
# parses as one binary number, one bit per cell, the newline bits acting
# as an always-wall column that stops left/right wrap-around.
T = bytes.maketrans(b"#.SE\n", b"01110")
# Abort the bitset search past this many level*cells, or when the
# frontier is still tiny after 48 levels: beyond that a plain queue
# search wins (long corridors, where the frontier stays tiny but every
# level still sweeps the whole big int).
LIMIT = 60_000_000


def deque_search(lines, C, R):
    """Bidirectional BFS on a wall-padded bytearray; visited cells are
    overwritten ('a' from S, 'v' from E -- neither is the wall '#', or a
    wall would read as the other side's visited set), so no separate
    visited set is needed. Expanding either side a level at a time, the
    first step onto the other side's visited cells closes a shortest
    path of da + db + 1 moves."""
    W = C + 2
    wall = b"#" * W
    g = bytearray(wall + b"".join(b"#" + ln + b"#" for ln in lines) + wall)
    s = g.find(83)  # 'S'
    e = g.find(69)  # 'E'
    g[s] = 97
    g[e] = 118
    qa = [s]
    qb = [e]
    ha = hb = 0
    da = db = 0
    while True:
        if len(qa) - ha <= len(qb) - hb:
            if ha == len(qa):
                return -1
            end = len(qa)
            while ha < end:
                i = qa[ha]
                ha += 1
                j = i - W
                c = g[j]
                if c == 46:
                    g[j] = 97
                    qa.append(j)
                elif c == 118:
                    return da + db + 1
                j = i + W
                c = g[j]
                if c == 46:
                    g[j] = 97
                    qa.append(j)
                elif c == 118:
                    return da + db + 1
                j = i - 1
                c = g[j]
                if c == 46:
                    g[j] = 97
                    qa.append(j)
                elif c == 118:
                    return da + db + 1
                j = i + 1
                c = g[j]
                if c == 46:
                    g[j] = 97
                    qa.append(j)
                elif c == 118:
                    return da + db + 1
            da += 1
        else:
            if hb == len(qb):
                return -1
            end = len(qb)
            while hb < end:
                i = qb[hb]
                hb += 1
                j = i - W
                c = g[j]
                if c == 46:
                    g[j] = 118
                    qb.append(j)
                elif c == 97:
                    return da + db + 1
                j = i + W
                c = g[j]
                if c == 46:
                    g[j] = 118
                    qb.append(j)
                elif c == 97:
                    return da + db + 1
                j = i - 1
                c = g[j]
                if c == 46:
                    g[j] = 118
                    qb.append(j)
                elif c == 97:
                    return da + db + 1
                j = i + 1
                c = g[j]
                if c == 46:
                    g[j] = 118
                    qb.append(j)
                elif c == 97:
                    return da + db + 1
            db += 1


def solve(seg):
    lines = seg.split(b"\n")
    if not lines[-1]:
        lines.pop()
    C = len(lines[0])
    R = len(lines)
    W = C + 1  # stride in bits, newline wall column included
    open_mask = int(seg.translate(T), 2)
    L = len(seg)
    i = seg.find(b"S")
    sr, sc = divmod(i, W)
    fa = 1 << (L - 1 - i)
    i = seg.find(b"E")
    er, ec = divmod(i, W)
    fb = 1 << (L - 1 - i)
    # No overlap is possible before the two searches have together
    # covered the Manhattan distance, so skip the check until then.
    near = abs(sr - er) + abs(sc - ec)
    va = fa
    vb = fb
    free_a = open_mask ^ fa
    free_b = open_mask ^ fb
    da = db = 0
    na = nb = 1
    cells = R * C
    levels = 0
    while True:
        # Expand the smaller frontier: a shut-in side dies at once, and
        # the first overlap of a fresh frontier with the other side's
        # visited set sits exactly on a shortest path.
        if na <= nb:
            fa = ((fa << 1) | (fa >> 1) | (fa << W) | (fa >> W)) & free_a
            if not fa:
                return -1
            da += 1
            if da + db >= near and fa & vb:
                return da + db
            va |= fa
            free_a ^= fa
            na = fa.bit_count()
        else:
            fb = ((fb << 1) | (fb >> 1) | (fb << W) | (fb >> W)) & free_b
            if not fb:
                return -1
            db += 1
            if da + db >= near and fb & va:
                return da + db
            vb |= fb
            free_b ^= fb
            nb = fb.bit_count()
        levels += 1
        if levels * cells > LIMIT or (
            levels >= 48 and na + nb <= 48 and cells > 20000
        ):
            return deque_search(lines, C, R)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    out = [str(solve(seg)) for seg in data.split(b"\n\n") if seg.strip()]
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write("\n".join(out) + "\n")


main()
