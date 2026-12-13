devices = [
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


def main():
    print("=== ALL NETWORK DEVICES ===")
    display_devices(devices)

    print("\n=== SWITCHES ONLY ===")
    switches = filter_devices(devices, device_type="switch")
    display_devices(switches)

    print("\n=== MUSCAT-HQ DEVICES ===")
    muscat_devices = filter_devices(devices, site="Muscat-HQ")
    display_devices(muscat_devices)


if __name__ == "__main__":
    main()