def longest_ones_bitwise(n: int) -> int:
    if n < 0:
        raise ValueError("Only non-negative integers are supported.")
    max_run = 0
    while n:
        n &= n << 1
        max_run += 1
    return max_run

if __name__ == "__main__":
    try:
        n = int(input("Enter a non-negative integer: ").strip())
    except ValueError:
        print("Invalid input. Please enter an integer.")
    else:
        print("Longest run of consecutive 1s:", longest_ones_bitwise(n))