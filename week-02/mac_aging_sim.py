AGED_OUT_SECONDS = 300


def learn_mac(table, mac, port, current_time):
    table[mac] = {"port": port, "last_seen": current_time}
    print(f"[t={current_time}s] Learned {mac} on {port}")


def age_out_entries(table, current_time, max_age=AGED_OUT_SECONDS):
    expired = [
        mac for mac, info in table.items()
        if current_time - info["last_seen"] >= max_age
    ]
    for mac in expired:
        print(f"[t={current_time}s] Aged out {mac} (was on {table[mac]['port']})")
        del table[mac]


def display_table(table, current_time):
    print(f"\n--- MAC Address Table at t={current_time}s ---")
    if not table:
        print("(empty)")
        return
    print(f"{'MAC Address':<20} {'Port':<8} {'Age (s)'}")
    for mac, info in table.items():
        age = current_time - info["last_seen"]
        print(f"{mac:<20} {info['port']:<8} {age}")
    print("-" * 40)


def main():
    mac_table = {}

    learn_mac(mac_table, "00:00:0C:11:11:11", "Fa0/1", 0)
    learn_mac(mac_table, "00:50:56:22:22:22", "Fa0/2", 100)
    display_table(mac_table, 100)

    # Refresh the first device so its timer resets
    learn_mac(mac_table, "00:00:0C:11:11:11", "Fa0/1", 250)

    # Advance time to 410s:
    # - 00:00:0C:11:11:11 age = 410 - 250 = 160s (kept)
    # - 00:50:56:22:22:22 age = 410 - 100 = 310s (aged out!)
    age_out_entries(mac_table, 410)
    display_table(mac_table, 410)


if __name__ == "__main__":
    main()
