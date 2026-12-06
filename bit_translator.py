def decimal_to_binary(decimal_number):
    """Convert a decimal number to binary with at least 8 characters."""
    if decimal_number < 0:
        raise ValueError("Decimal number must be non-negative")
    binary_string = bin(decimal_number).replace("0b", "")
    return binary_string.zfill(8)

def binary_to_decimal(binary_string):
    """Convert a binary string to decimal."""
    if not all(bit in '01' for bit in binary_string):
        raise ValueError("Binary string must only contain '0' and '1'")
    return int(binary_string, 2)

def main():
    while True:
        print("\nBinary/Decimal Converter")
        print("1. Convert Decimal to Binary")
        print("2. Convert Binary to Decimal")
        print("3. Exit")

        choice = input("Enter your choice (1/2/3): ")

        if choice == '1':
            decimal_number = int(input("Enter a decimal number: "))
            try:
                binary_string = decimal_to_binary(decimal_number)
                print(f"Binary representation: {binary_string}")
            except ValueError as e:
                print(e)
        elif choice == '2':
            binary_string = input("Enter a binary string: ")
            try:
                decimal_number = binary_to_decimal(binary_string)
                print(f"Decimal representation: {decimal_number}")
            except ValueError as e:
                print(e)
        elif choice == '3':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
