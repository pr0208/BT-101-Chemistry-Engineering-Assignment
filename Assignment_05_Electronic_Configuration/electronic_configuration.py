"""
BT-101 Engineering Chemistry - Programming Assignment No. 5
Unit VII: Periodic Properties
Title: Electronic Configuration and Periodic Properties Calculator
"""

# Aufbau filling order: (principal quantum number n, subshell letter, max capacity)
AUFBAU_ORDER = [
    (1, "s", 2),
    (2, "s", 2), (2, "p", 6),
    (3, "s", 2), (3, "p", 6),
    (4, "s", 2), (3, "d", 10), (4, "p", 6),
    (5, "s", 2), (4, "d", 10), (5, "p", 6),
    (6, "s", 2), (4, "f", 14), (5, "d", 10), (6, "p", 6),
    (7, "s", 2), (5, "f", 14), (6, "d", 10), (7, "p", 6),
]

# Well-known Aufbau exceptions (atomic_number: {subshell: electrons_override})
EXCEPTIONS = {
    24: {"4s": 1, "3d": 5},   # Cr
    29: {"4s": 1, "3d": 10},  # Cu
    41: {"5s": 1, "4d": 4},   # Nb
    42: {"5s": 1, "4d": 5},   # Mo
    44: {"5s": 1, "4d": 7},   # Ru
    45: {"5s": 1, "4d": 8},   # Rh
    46: {"5s": 0, "4d": 10},  # Pd
    47: {"5s": 1, "4d": 10},  # Ag
    78: {"6s": 1, "5d": 9},   # Pt
    79: {"6s": 1, "5d": 10},  # Au
}

FIRST_20_ELEMENTS = [
    (1, "H", "Hydrogen"), (2, "He", "Helium"),
    (3, "Li", "Lithium"), (4, "Be", "Beryllium"), (5, "B", "Boron"),
    (6, "C", "Carbon"), (7, "N", "Nitrogen"), (8, "O", "Oxygen"),
    (9, "F", "Fluorine"), (10, "Ne", "Neon"),
    (11, "Na", "Sodium"), (12, "Mg", "Magnesium"), (13, "Al", "Aluminum"),
    (14, "Si", "Silicon"), (15, "P", "Phosphorus"), (16, "S", "Sulfur"),
    (17, "Cl", "Chlorine"), (18, "Ar", "Argon"),
    (19, "K", "Potassium"), (20, "Ca", "Calcium"),
]


def get_electronic_configuration(z: int) -> list[tuple[int, str, int]]:
    """Compute electronic configuration as a list of (n, subshell, count) using Aufbau principle."""
    if not 1 <= z <= 118:
        raise ValueError("Atomic number Z must be between 1 and 118.")

    remaining = z
    filled: dict[str, int] = {}
    order_keys: list[tuple[int, str]] = []

    for n, sub, cap in AUFBAU_ORDER:
        key = f"{n}{sub}"
        order_keys.append((n, sub))
        if remaining <= 0:
            break
        take = min(remaining, cap)
        filled[key] = take
        remaining -= take

    if z in EXCEPTIONS:
        for sub_key, count in EXCEPTIONS[z].items():
            filled[sub_key] = count

    result = []
    for n, sub in order_keys:
        key = f"{n}{sub}"
        if filled.get(key, 0) > 0:
            result.append((n, sub, filled[key]))
    return result


def analyze_element(z: int) -> dict:
    """Determine configuration, period, block, valence electrons, and classification."""
    config = get_electronic_configuration(z)
    config_str = " ".join(f"{n}{sub}^{cnt}" for n, sub, cnt in config)

    period = max(n for n, _, _ in config)

    # Differentiating (last added) subshell determines the block
    # Note: Helium (Z=2) is placed in p-block (Group 18) on periodic table, though its last electron enters 1s
    last_subshell = config[-1][1]
    if z in EXCEPTIONS:
        # For Cr, Cu, etc., the differentiating electron is still d-block
        block = "d"
    elif z == 2:
        block = "s (Group 18 / Noble Gas)"
    else:
        block = last_subshell

    if block.startswith("s") or block == "p":
        classification = "Representative Element (Main Group)"
    elif block == "d":
        classification = "Transition Element"
    else:
        classification = "Inner-Transition Element"

    # Valence electrons: electrons in outermost shell (n == period), plus incomplete d/f for transition/inner-transition
    outer_electrons = sum(cnt for n, _, cnt in config if n == period)
    if block == "d":
        d_electrons = sum(cnt for n, sub, cnt in config if n == period - 1 and sub == "d")
        valence_electrons = outer_electrons + d_electrons
    elif block == "f":
        f_electrons = sum(cnt for n, sub, cnt in config if n == period - 2 and sub == "f")
        d_electrons = sum(cnt for n, sub, cnt in config if n == period - 1 and sub == "d")
        valence_electrons = outer_electrons + d_electrons + f_electrons
    else:
        valence_electrons = outer_electrons

    return {
        "z": z,
        "config": config_str,
        "period": period,
        "block": block,
        "valence_electrons": valence_electrons,
        "classification": classification,
    }


def run_single_element() -> None:
    try:
        z = int(input("Enter Atomic Number Z (1-118): "))
        info = analyze_element(z)
        print("\n--- Electronic Configuration & Periodic Properties ---")
        print(f"Atomic Number (Z)        : {info['z']}")
        print(f"Electronic Configuration : {info['config']}")
        print(f"Period                   : {info['period']}")
        print(f"Block                    : {info['block']}-block")
        print(f"Valence Electrons        : {info['valence_electrons']}")
        print(f"Classification           : {info['classification']}")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def show_first_20_database() -> None:
    print("\n--- Database of First 20 Elements ---")
    print(f"{'Z':<4} {'Sym':<5} {'Name':<12} {'Electronic Configuration':<28} {'Valence e-'}")
    print("-" * 66)
    for z, sym, name in FIRST_20_ELEMENTS:
        info = analyze_element(z)
        print(f"{z:<4} {sym:<5} {name:<12} {info['config']:<28} {info['valence_electrons']}")


def main() -> None:
    while True:
        print("\n=== Assignment 5: Electronic Configuration & Periodic Properties ===")
        print("1. Analyze Element by Atomic Number (1-118)")
        print("2. Display First 20 Elements Database")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            run_single_element()
        elif choice == "2":
            show_first_20_database()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
