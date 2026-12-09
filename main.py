import os

ENTRY = "ETH falls tomorrow, Dec 10, to $1,355.00 as the Fed's Dec 9 25bp hike to 4.00%-4.25% drains dollar liquidity. A Binance ETH/USDT trade above $1,467.20 proves this call wrong."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
