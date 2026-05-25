def triangular(n: int) -> int:
    return n * (n + 1) // 2


def main() -> None:
    value = triangular(16) + 7
    print(f"parfit-counter={value}")


if __name__ == "__main__":
    main()

