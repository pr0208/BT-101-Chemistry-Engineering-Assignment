"""
BT-101 Engineering Chemistry - Programming Assignment No. 8
IR Spectroscopy
Title: IR Functional Group Identification System
"""

IR_RANGES = [
    {"min": 3200, "max": 3600, "group": "O-H (Alcohol / Phenol)", "bond": "O-H stretching (broad)"},
    {"min": 3300, "max": 3500, "group": "N-H (Amine / Amide)", "bond": "N-H stretching"},
    {"min": 3000, "max": 3100, "group": "=C-H (Alkene / Aromatic)", "bond": "sp2 C-H stretching"},
    {"min": 2850, "max": 3000, "group": "C-H (Alkane)", "bond": "sp3 C-H stretching"},
    {"min": 2500, "max": 3300, "group": "O-H (Carboxylic Acid)", "bond": "Very broad O-H stretching"},
    {"min": 2100, "max": 2260, "group": "C≡N / C≡C (Nitrile / Alkyne)", "bond": "Triple bond stretching"},
    {"min": 1680, "max": 1760, "group": "C=O (Carbonyl: Ketone / Aldehyde / Acid / Ester)", "bond": "Strong C=O stretching (around 1700 cm^-1)"},
    {"min": 1600, "max": 1680, "group": "C=C (Alkene / Aromatic ring)", "bond": "C=C stretching"},
    {"min": 1050, "max": 1300, "group": "C-O (Alcohol / Ether / Ester)", "bond": "C-O stretching"},
    {"min": 500,  "max": 800,  "group": "C-X (Alkyl Halide: Cl, Br, I)", "bond": "Carbon-halogen stretching"},
]


def identify_functional_groups(wavenumber: float) -> list[dict]:
    """Return all IR functional group entries whose range contains the wavenumber."""
    if wavenumber <= 0:
        raise ValueError("Wavenumber must be a positive number (cm^-1).")
    return [entry for entry in IR_RANGES if entry["min"] <= wavenumber <= entry["max"]]


def run_lookup() -> None:
    try:
        wn = float(input("Enter IR absorption peak wavenumber (cm^-1): "))
        matches = identify_functional_groups(wn)
        print(f"\n--- IR Peak Analysis ({wn:.1f} cm^-1) ---")
        if matches:
            for idx, m in enumerate(matches, 1):
                print(f"{idx}. {m['group']} | Range: {m['min']}-{m['max']} cm^-1 | {m['bond']}")
        else:
            print("No standard functional group matched in the reference table.")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def show_reference_table() -> None:
    print("\n--- IR Absorption Frequency Reference Table ---")
    print(f"{'Wavenumber (cm^-1)':<20} | {'Probable Functional Group'}")
    print("-" * 72)
    for entry in IR_RANGES:
        rng = f"{entry['min']} - {entry['max']}"
        print(f"{rng:<20} | {entry['group']}")


def main() -> None:
    while True:
        print("\n=== Assignment 8: IR Functional Group Identification ===")
        print("1. Identify Functional Group from IR Peak (cm^-1)")
        print("2. Display IR Reference Table")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            run_lookup()
        elif choice == "2":
            show_reference_table()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
