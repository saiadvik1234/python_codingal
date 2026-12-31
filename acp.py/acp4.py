def decimal_to_binary(decimal_num):
    if decimal_num == 0:
        return "0"

    is_negative = decimal_num < 0
    num = abs(decimal_num)
    binary_digits = ""

    while num > 0:
        remainder = num % 2
        binary_digits = str(remainder) + binary_digits
        num = num // 2

    return "-" + binary_digits if is_negative else binary_digits


def main():
    while True:
        user_input = input("Enter a decimal number (or 'q' to quit): ").strip()
        if user_input.lower() == "q":
            break

        try:
            decimal_num = int(user_input)
            binary_result = decimal_to_binary(decimal_num)
            print(f"Binary of {decimal_num} is: {binary_result}")
        except ValueError:
            print("Please enter a valid whole number.")


if __name__ == "__main__":
    main()