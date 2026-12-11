"""0/1 Knapsack Blitz: exact solver, fastest method per case.

Reads the batch from /input/<id>.in and writes answers to /output/<id>.out.
Python 3.13, standard library only, no network.

Every case meets at least one of four bounds (RULES.txt), so the solver
picks, case by case, the cheapest exact method that bound allows:

- every usable item fits: the answer is their total value;
- n * W <= 2,000,000: DP over capacities;
- n * total value <= 2,000,000: DP over values;
- n <= 30: meet in the middle.

The DP loops use list comprehensions plus map(max/min), which run the
per-cell work far faster than textbook nested loops in CPython. A
Pareto-frontier DP is kept as a fallback for a case that meets none of
the bounds above (the rules say that cannot happen).
"""

import bisect
import os

CAP_LIMIT = 2_000_000


def dp_capacity(items, W):
    """Max value with capacity W. items: (weight, value), weight <= W."""
    dp = [0] * (W + 1)
    for w, v in items:
        # new values for capacities w..W are dp[c - w] + v
        shifted = [x + v for x in dp[: W + 1 - w]]
        dp[w:] = list(map(max, dp[w:], shifted))
    return dp[W]


def dp_value(items, W, total_value):
    """Max value with capacity W, DP over value: dp[v] = min weight."""
    inf = W + 1
    dp = [inf] * (total_value + 1)
    dp[0] = 0
    for w, v in items:
        shifted = [x + w for x in dp[: total_value + 1 - v]]
        dp[v:] = list(map(min, dp[v:], shifted))
    for value in range(total_value, -1, -1):
        if dp[value] <= W:
            return value
    return 0


def _enum_sums(part, W):
    sums = [(0, 0)]
    for w, v in part:
        sums += [(sw + w, sv + v) for sw, sv in sums if sw + w <= W]
    return sums


def meet_in_the_middle(items, W):
    """Exact for n <= 30: enumerate both halves, prune, binary search."""
    half = len(items) // 2
    left = _enum_sums(items[:half], W)
    left.sort(key=lambda t: t[0])
    pruned_left = []
    best_left = -1
    for w, v in left:
        if v > best_left:
            best_left = v
            pruned_left.append((w, v))
    right = _enum_sums(items[half:], W)
    right.sort(key=lambda t: t[0])
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            best = v
            rw.append(w)
            rv.append(v)
    ans = 0
    for w, v in pruned_left:
        i = bisect.bisect_right(rw, W - w) - 1
        if i >= 0:
            total = v + rv[i]
            if total > ans:
                ans = total
    return ans


def pareto_dp(items, W):
    """Exact fallback: keep only (weight, value) pairs no other beats."""
    states = [(0, 0)]
    for w, v in items:
        merged = states + [(sw + w, sv + v) for sw, sv in states
                           if sw + w <= W]
        merged.sort(key=lambda t: (t[0], -t[1]))
        pruned = []
        best = -1
        for sw, sv in merged:
            if sv > best:
                best = sv
                pruned.append((sw, sv))
        states = pruned
    return states[-1][1] if states else 0


def solve_case(items, W):
    """items: usable (weight <= W, value > 0) pairs. Returns max value."""
    n = len(items)
    if n == 0:
        return 0
    total_weight = 0
    total_value = 0
    for w, v in items:
        total_weight += w
        total_value += v
    if total_weight <= W:
        return total_value
    cost_cap = n * W
    cost_val = n * total_value
    options = []
    if cost_cap <= CAP_LIMIT:
        options.append((cost_cap, "cap"))
    if cost_val <= CAP_LIMIT:
        options.append((cost_val, "val"))
    if n <= 30:
        options.append((1 << (n // 2 + 1), "mitm"))
    if not options:
        return pareto_dp(items, W)
    options.sort()
    method = options[0][1]
    if method == "cap":
        return dp_capacity(items, W)
    if method == "val":
        return dp_value(items, W, total_value)
    return meet_in_the_middle(items, W)


def solve(data):
    """Parse the whole batch and return the answer lines."""
    nums = list(map(int, data.split()))
    if not nums:
        return []
    pos = 0
    t = nums[pos]
    pos += 1
    out = []
    for _ in range(t):
        n_in, W = nums[pos], nums[pos + 1]
        pos += 2
        items = []
        for _ in range(n_in):
            w, v = nums[pos], nums[pos + 1]
            pos += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    return out


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    in_path = os.path.join(in_dir, names[0])
    stem = names[0][:-3] if names[0].endswith(".in") else names[0]
    with open(in_path, "rb") as fh:
        data = fh.read()
    lines = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines))
        if lines:
            fh.write("\n")


if __name__ == "__main__":
    main()
