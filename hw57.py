def longest_consecutive_ones(number: int) -> int:
    number = abs(number)
    max_run = 0
    run = 0
    while number:
        if number & 1:
            run += 1
            if run > max_run:
                max_run = run
        else:
            run = 0
        number >>= 1
    return max_run

def main():
    try:
        s = input("Enter an integer: ").strip()
        n = int(s)
    except ValueError:
        print("That's not a valid integer.")
        return
    result = longest_consecutive_ones(n)
    print(f"Longest consecutive 1s in binary of {n} = {result}")

if __name__ == "__main__":
    main()