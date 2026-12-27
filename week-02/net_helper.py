from mac_helper import is_valid_mac, lookup_vendor, normalise_mac
from base_converter import dec_to_bin, dec_to_hex

def show_menu():
    print("\n=== Network Foundations Helper ===")
    print("1. Validate MAC Address")
    print("2. Lookup MAC Vendor (OUI)")
    print("3. Decimal to Binary")
    print("4. Decimal to Hexadecimal")
    print("5. Exit")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            mac = input("Enter MAC address: ")
            if is_valid_mac(mac):
                print(f"Valid MAC: {normalise_mac(mac)}")
            else:
                print("Invalid MAC address.")

        elif choice == "2":
            mac = input("Enter MAC address: ")
            if is_valid_mac(mac):
                vendor = lookup_vendor(mac)
                print(f"OUI: {normalise_mac(mac)[:6]} | Vendor: {vendor}")
            else:
                print("Invalid MAC address.")

        elif choice == "3":
            try:
                num = int(input("Enter a non-negative decimal number: "))
                if num < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Binary: {dec_to_bin(num)}")
            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "4":
            try:
                num = int(input("Enter a non-negative decimal number: "))
                if num < 0:
                    print("Please enter a non-negative integer.")
                else:
                    print(f"Hex: {dec_to_hex(num)}")
            except ValueError:
                print("Please enter a valid whole number.")

        elif choice == "5":
            print("Exiting. Happy studying!")
            break

        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
