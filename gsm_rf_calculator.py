print("GSM RF Frequency Calculator")

while True:
    band = input("Enter GSM band (900, 1800, 1900): ")

    if band == "900":
        duplex_spacing = 45
        min_freq = 890
        max_freq = 915

    elif band == "1800":
        duplex_spacing = 95
        min_freq = 1710
        max_freq = 1785

    elif band == "1900":
        duplex_spacing = 80
        min_freq = 1850
        max_freq = 1910

    else:
        print("ERROR: Invalid GSM band")
        continue

    uplink = float(input("Enter uplink frequency (MHz): "))

    if min_freq <= uplink <= max_freq:
        downlink = uplink + duplex_spacing

        print("-" * 40)
        print("GSM RF FREQUENCY RESULTS")
        print("-" * 40)
        print(f"GSM Band          : {band}")
        print(f"Uplink Frequency  : {uplink:.2f} MHz")
        print(f"Downlink Frequency: {downlink:.2f} MHz")
        print(f"Duplex Spacing    : {duplex_spacing} MHz")
        print("-" * 40)

    else:
        print("ERROR: Uplink frequency outside the selected GSM band")

    answer = input("Calculate another frequency? (yes/no): ")

    if answer.lower() == "no":
        print("GSM calculation session completed")
        break