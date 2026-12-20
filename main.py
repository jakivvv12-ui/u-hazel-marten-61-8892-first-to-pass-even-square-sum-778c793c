import os


def solve(data):
    total = 0
    cache = {}
    for tok in data.split():
        # Parity from the last digit byte ('0' is 48, so byte & 1 == digit & 1):
        # odd tokens never pay for an int() conversion, even at 1,000 digits.
        if tok[-1] & 1:
            continue
        sq = cache.get(tok)
        if sq is None:
            x = int(tok)
            sq = x * x
            cache[tok] = sq
        total += sq
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(in_dir):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(in_dir, name), "rb") as f:
            data = f.read()
        answer = solve(data)
        out_name = name[:-3] + ".out"
        with open(os.path.join(out_dir, out_name), "wb") as f:
            f.write(str(answer).encode() + b"\n")


if __name__ == "__main__":
    main()
