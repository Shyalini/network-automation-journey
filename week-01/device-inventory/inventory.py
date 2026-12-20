import json, ipaddress
from pathlib import Path

DATA_FILE = Path(__file__).parent/"devices.json"

try:
    ipaddress.IPv4Address(ipaddress)
except ValueError:
    print(f"Invalid IPv4 address: '{ipaddress}'.")

DEFAULT_DEVICES = [
    {
        "hostname": "RTR-MCT-01",
        "device_type": "router",
        "ip_address": "10.10.1.1",
        "site": "Muscat-HQ",
        "status": "up",
    },
    {
        "hostname": "SW-MCT-01",
        "device_type": "switch",
        "ip_address": "10.10.1.2",
        "site": "Muscat-HQ",
        "status": "up",
    },
    {
        "hostname": "FW-MCT-01",
        "device_type": "firewall",
        "ip_address": "10.10.1.254",
        "site": "Muscat-HQ",
        "status": "up",
    },
    {
        "hostname": "RTR-SOH-01",
        "device_type": "router",
        "ip_address": "10.20.1.1",
        "site": "Sohar-Branch",
        "status": "down",
    },
]


def display_devices(device_list):
    if not device_list:
        print("No matching devices found.")
        return

    print(f"{'HOSTNAME':<12} | {'TYPE':<10} | {'IP ADDRESS':<14} | {'SITE':<14} | STATUS")
    print("-" * 65)
    for device in device_list:
        print(
            f"{device['hostname']:<12} | "
            f"{device['device_type']:<10} | "
            f"{device['ip_address']:<14} | "
            f"{device['site']:<14} | "
            f"{device['status'].upper()}"
        )


def filter_devices(device_list, device_type=None, site=None):
    results = []
    for device in device_list:
        if device_type and device["device_type"].lower() != device_type.lower():
            continue
        if site and device["site"].lower() != site.lower():
            continue
        results.append(device)
    return results

def add_device(device_list):
    hostname = input("Enter hostname: ").strip()
    if any(d["hostname"].lower() == hostname.lower() for d in device_list):
        print(f"Device '{hostname}' already exists.")
        return

    device_type = input("Enter device type (router/switch/firewall): ").strip().lower()
    ip_address = input("Enter IP address: ").strip()
    site = input("Enter site: ").strip()
    status = input("Enter status (up/down): ").strip().lower()

    if status not in ("up", "down"):
        print("Invalid status. Must be 'up' or 'down'.")
        return

    device_list.append({
        "hostname": hostname,
        "device_type": device_type,
        "ip_address": ip_address,
        "site": site,
        "status": status,
    })
    print(f"Added {hostname} successfully.")

def update_device_status(device_list):
    hostname = input("Enter hostname to update: ").strip()
    for device in device_list:
        if device["hostname"].lower() == hostname.lower():
            new_status = input("Enter new status (up/down): ").lower().strip()
            if new_status in ("up" , "down"):
                device["status"] = new_status
                print(f"Status of {device['hostname']} updated successfully.")
                return
            else:
                print("Invalid status. Must be 'up' or 'down'.")
                return
    print(f"Device '{hostname}' not found.")


def load_devices():
    if not DATA_FILE.exists():
        save_devices(DEFAULT_DEVICES)
        return list(DEFAULT_DEVICES)
    with DATA_FILE.open("r", encoding="utf-8") as f:
        return json.load(f)


def save_devices(device_list):
    with DATA_FILE.open("w", encoding="utf-8") as f:
        json.dump(device_list, f, indent=4)

def delete_device(device_list):
    hostname = input("Enter hostname to delete: ").strip()
    for device in device_list:
        if device["hostname"].lower() == hostname.lower():
            device_list.remove(device)
             print(f"Device '{device['hostname']}' deleted successfully.")
            return
    print(f"Device '{hostname}' not found.")

def main():
    devices = load_devices()
    
    while True:
        print("\n=== DEVICE INVENTORY CLI ===")
        print("1. View all devices")
        print("2. Filter devices (by type or site)")
        print("3. Add a new device")
        print("4. Update device status")
        print("5. Delete a device")
        print("6. Exit")
        

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            display_devices(devices)
        elif choice == "2":
            d_type = input("Filter by device type (or press Enter to skip): ").strip()
            site = input("Filter by site (or press Enter to skip): ").strip()
            results = filter_devices(
                devices,
                device_type=d_type or None,
                site=site or None,
            )
            display_devices(results)
        elif choice == "3":
            add_device(devices)
            save_devices(devices)
        elif choice == "4":
            update_device_status(devices)
            save_devices(devices)
        elif choice == "5":
            delete_device(devices)
            save_devices(devices)
        elif choice == "6":
            print("Exiting Device Inventory CLI.")
            break
        else:
            print("Invalid choice. Please enter 1-6.")



if __name__ == "__main__":
    main()