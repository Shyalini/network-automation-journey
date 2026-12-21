def is_valid_mac(mac):
    mac = mac.replace(":", "").replace("-", "").replace(".", "")
    if len(mac) == 12:
        for i in mac:
            if i not in "0123456789ABCDEF":
                print("It is not a valid mac address")
                return
        print("It is a valid mac address")
        return
    print("It is not a valid mac address")

def main():
    mac_addr = input("Enter mac address: ").strip().upper()
    is_valid_mac(mac_addr)

if __name__ == "__main__":
    main()
