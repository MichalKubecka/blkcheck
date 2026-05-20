import argparse


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument("device", help="Block device path")

    parser.add_argument(
        "-r",
        "--read",
        action="store_true",
        help="Run read test"
    )

    parser.add_argument(
        "-w",
        "--write",
        action="store_true",
        help="Run write test"
    )

    args = parser.parse_args()

    print(f"Device: {args.device}")
    print(f"Read test: {args.read}")
    print(f"Write test: {args.write}")

if __name__ == "__main__":
    main()