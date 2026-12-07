# Recursive Fibonacci function
def fibonacci(n):
    print(f"Calling fibonacci({n})")  # Debug statement

    # Base cases
    if n < 0:
        return -1
    elif n == 0:
        print("Base case reached: returning 0")
        return 0
    elif n == 1:
        print("Base case reached: returning 1")
        return 1

    # Recursive case
    result = fibonacci(n - 1) + fibonacci(n - 2)
    print(f"Returning {result} for fibonacci({n})")
    return result


if __name__ == "__main__":
    start_num = int(input("Enter a Fibonacci number position: "))
    print(f"fibonacci({start_num}) is {fibonacci(start_num)}")
