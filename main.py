import os
import glob


def solve_one(grid, w, start, goal):
    # grid: bytearray padded with a wall border, width w.
    # Marks in place: 35 '#'=wall, 65 'A'=seen from start,
    # 66 'B'=seen from goal. Frontiers are plain lists of cell
    # indices; distances are level counters, never dicts.
    grid[start] = 65
    grid[goal] = 66
    fa = [start]
    fb = [goal]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nxt = []
            ap = nxt.append
            for cell in fa:
                nb = cell - w
                v = grid[nb]
                if v == 66:
                    return da + db
                if v == 46:
                    grid[nb] = 65
                    ap(nb)
                nb = cell + w
                v = grid[nb]
                if v == 66:
                    return da + db
                if v == 46:
                    grid[nb] = 65
                    ap(nb)
                nb = cell - 1
                v = grid[nb]
                if v == 66:
                    return da + db
                if v == 46:
                    grid[nb] = 65
                    ap(nb)
                nb = cell + 1
                v = grid[nb]
                if v == 66:
                    return da + db
                if v == 46:
                    grid[nb] = 65
                    ap(nb)
            fa = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for cell in fb:
                nb = cell - w
                v = grid[nb]
                if v == 65:
                    return da + db
                if v == 46:
                    grid[nb] = 66
                    ap(nb)
                nb = cell + w
                v = grid[nb]
                if v == 65:
                    return da + db
                if v == 46:
                    grid[nb] = 66
                    ap(nb)
                nb = cell - 1
                v = grid[nb]
                if v == 65:
                    return da + db
                if v == 46:
                    grid[nb] = 66
                    ap(nb)
                nb = cell + 1
                v = grid[nb]
                if v == 65:
                    return da + db
                if v == 46:
                    grid[nb] = 66
                    ap(nb)
            fb = nxt
    return -1


def solve_bytes(raw):
    out = []
    # Split mazes on the blank line; rows keep their bytes.
    for chunk in raw.split(b"\n\n"):
        if not chunk.strip():
            continue
        body = chunk.strip(b"\n")
        c = body.find(b"\n")
        if c < 0:
            c = len(body)
        w = c + 1
        # The newline at each row end is the side wall; add only
        # a wall row above and below. Marks treat 10 as wall.
        grid = bytearray(b"#" * w + body + b"\n" + b"#" * w)
        start = grid.find(83)
        goal = grid.find(69)
        if grid.count(35) == 2 * w:
            sr, sc = divmod(start, w)
            gr, gc = divmod(goal, w)
            out.append(str(abs(sr - gr) + abs(sc - gc)))
        else:
            out.append(str(solve_one(grid, w, start, goal)))
    return "\n".join(out) + "\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    files = sorted(glob.glob(os.path.join(in_dir, "*.in")))
    os.makedirs(out_dir, exist_ok=True)
    for path in files:
        name = os.path.basename(path)[:-3]
        with open(path, "rb") as fh:
            result = solve_bytes(fh.read())
        with open(os.path.join(out_dir, name + ".out"), "w") as fh:
            fh.write(result)


if __name__ == "__main__":
    main()
