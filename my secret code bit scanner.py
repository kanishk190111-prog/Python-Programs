def main():
    secret_code = int(input("Enter secret code (integer): "))
    access_key = int(input("Enter access key (integer): "))
    bit_pos = int(input("Enter bit position to inspect/flip (0 = LSB): "))
    shift_by = int(input("Enter number of positions to shift: "))

    print("\n--- Binary Representation ---")
    print(f"Secret Code ({secret_code}): {bin(secret_code)}")
    print(f"Access Key  ({access_key}): {bin(access_key)}")

    print("\n--- Scan & Compare ---")
    bit_is_set = (secret_code >> bit_pos) & 1
    common_bits = secret_code & access_key
    combined_bits = secret_code | access_key
    diff_bits = secret_code ^ access_key
    print(f"Bit {bit_pos} of secret code: {bit_is_set}")
    print(f"Common 1-bits (AND): {common_bits} ({bin(common_bits)})")
    print(f"Combined 1-bits (OR): {combined_bits} ({bin(combined_bits)})")
    print(f"Different bits (XOR): {diff_bits} ({bin(diff_bits)})")

    print("\n--- Flip Bit ---")
    flipped_code = secret_code ^ (1 << bit_pos)
    print(f"After flipping bit {bit_pos}: {flipped_code} ({bin(flipped_code)})")

    print("\n--- Shift Bits ---")
    left_shifted = secret_code << shift_by
    right_shifted = secret_code >> shift_by
    print(f"Left shift by {shift_by}:  {left_shifted} ({bin(left_shifted)})")
    print(f"Right shift by {shift_by}: {right_shifted} ({bin(right_shifted)})")

    print("\n--- Count Set Bits (1s) ---")
    temp = secret_code
    set_bits = 0
    while temp > 0:
        set_bits += temp & 1
        temp >>= 1
    print(f"Set bits in secret code: {set_bits}")
    print(f"Set bits in access key:  {access_key.bit_count()}")


if __name__ == "__main__":
    main()