def dec_to_bin(n):
    r = ""
    if n == 0:
        return "0"
    while n > 0:
        r += str(n % 2)
        n = n // 2
    return r[::-1]

def dec_to_hex(n):
    lookup = "0123456789ABCDEF"
    r = ""
    if n == 0:
        return "0"
    while n > 0:
        r += lookup[n % 16]
        n = n // 16
    return r[::-1]

def main():
    num = int(input("Enter a non-negative decimal number: "))
    if num < 0:
        print("Please enter a non-negative integer.")
        return
    print(f"Binary: {dec_to_bin(num)}")
    print(f"Hex:    {dec_to_hex(num)}")
    
if __name__ == "__main__":
    main()