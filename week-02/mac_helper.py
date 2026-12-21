OUI_VENDORS = {
    "00000C": "Cisco Systems",
    "001A2B": "Ayecom Technology",
    "005056": "VMware",
    "001B63": "Apple",
    "3C5AB4": "Google",
    "A45E60": "Apple",
    "D4BED9": "Dell",
    "F01898": "Apple",
}

def normalise_mac(mac):
    return mac.replace(":", "").replace("-", "").replace(".", "")

def is_valid_mac(mac):
    cleaned = normalise_mac(mac)
    if len(cleaned) != 12:
        return False
    return all(ch in "0123456789ABCDEF" for ch in cleaned)

def lookup_vendor(mac):
    cleaned = normalise_mac(mac)
    oui = cleaned[:6]
    return OUI_VENDORS.get(oui, "Unknown Vendor")
def main():
    mac_addr = input("Enter mac address: ").strip().upper()
    if is_valid_mac(mac_addr):
        vendor = lookup_vendor(mac_addr)
        print(f"Valid MAC address | OUI: {normalise_mac(mac_addr)[:6]} | Vendor: {vendor}")
    else: 
        print("It is not a valid MAC address.")
if __name__ == "__main__":
    main()
