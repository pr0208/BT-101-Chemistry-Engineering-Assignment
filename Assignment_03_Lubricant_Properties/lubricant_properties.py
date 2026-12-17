"""
BT-101 Engineering Chemistry - Programming Assignment No. 3
Unit III: Lubricants and Lubrication
Title: Lubricant Property Calculator (Viscosity Ratio, Viscosity Index, Thermal & Cold Properties)
"""

import math

# Standard ASTM D2270 reference table: (nu_100_cSt, L, H)
ASTM_D2270_TABLE = [
    (2.0, 7.994, 6.394),
    (3.0, 14.10, 11.65),
    (4.0, 21.62, 17.30),
    (5.0, 30.80, 23.65),
    (6.0, 42.95, 31.43),
    (8.0, 72.90, 48.55),
    (10.0, 111.7, 68.56),
    (12.0, 159.3, 91.04),
    (15.0, 246.5, 129.0),
    (20.0, 429.0, 200.8),
    (25.0, 657.9, 282.3),
    (30.0, 932.2, 372.6),
    (40.0, 1612.0, 577.1),
    (50.0, 2472.0, 811.4),
    (60.0, 3504.0, 1072.0),
    (70.0, 4707.0, 1358.0),
]


def interpolate_lh(nu_100: float) -> tuple[float, float]:
    """Linearly interpolate L and H from ASTM D2270 reference table for nu_100."""
    if nu_100 < ASTM_D2270_TABLE[0][0] or nu_100 > ASTM_D2270_TABLE[-1][0]:
        raise ValueError(
            f"Kinematic viscosity at 100°C ({nu_100} cSt) is outside the supported "
            f"reference range ({ASTM_D2270_TABLE[0][0]} to {ASTM_D2270_TABLE[-1][0]} cSt)."
        )

    for i in range(len(ASTM_D2270_TABLE) - 1):
        y1, l1, h1 = ASTM_D2270_TABLE[i]
        y2, l2, h2 = ASTM_D2270_TABLE[i + 1]
        if y1 <= nu_100 <= y2:
            t = (nu_100 - y1) / (y2 - y1)
            return l1 + t * (l2 - l1), h1 + t * (h2 - h1)

    _, l_last, h_last = ASTM_D2270_TABLE[-1]
    return l_last, h_last


def calculate_viscosity_index(nu_40: float, nu_100: float) -> float:
    """
    Calculate Viscosity Index (VI) using ASTM D2270:
      - If nu_40 >= H (VI <= 100): VI = ((L - U) / (L - H)) * 100
      - If nu_40 < H  (VI > 100):  VI = 100 + ((10^N - 1) / 0.00715),
        where N = (log10(H) - log10(U)) / log10(Y)
    """
    if nu_40 <= 0 or nu_100 <= 0:
        raise ValueError("Kinematic viscosities must be positive numbers.")

    l_val, h_val = interpolate_lh(nu_100)
    if nu_40 >= h_val:
        return ((l_val - nu_40) / (l_val - h_val)) * 100.0

    n_val = (math.log10(h_val) - math.log10(nu_40)) / math.log10(nu_100)
    return 100.0 + ((10.0 ** n_val) - 1.0) / 0.00715


def analyze_lubricant() -> None:
    try:
        nu_40 = float(input("Enter kinematic viscosity at 40°C (cSt): "))
        nu_100 = float(input("Enter kinematic viscosity at 100°C (cSt): "))
        flash_pt = float(input("Enter Flash Point (°C): "))
        fire_pt = float(input("Enter Fire Point (°C): "))
        cloud_pt = float(input("Enter Cloud Point (°C): "))
        pour_pt = float(input("Enter Pour Point (°C): "))

        vis_ratio = nu_40 / nu_100
        vi = calculate_viscosity_index(nu_40, nu_100)

        print("\n--- Lubricant Property Report ---")
        print(f"Kinematic Viscosity (40°C / 100°C) : {nu_40:.2f} cSt / {nu_100:.2f} cSt")
        print(f"Viscosity Ratio (nu_40 / nu_100)   : {vis_ratio:.2f}")
        print(f"Viscosity Index (VI)               : {vi:.2f}")
        print(f"Flash Point                        : {flash_pt:.1f} °C")
        print(f"Fire Point                         : {fire_pt:.1f} °C")
        if fire_pt > flash_pt:
            print("Fire vs Flash Check                : Valid (Fire point is higher than Flash point)")
        else:
            print("Fire vs Flash Check                : Warning (Fire point should be higher than Flash point)")
        print(f"Cloud Point                        : {cloud_pt:.1f} °C")
        print(f"Pour Point                         : {pour_pt:.1f} °C")
        if pour_pt <= cloud_pt:
            print("Cold-Flow Check                    : Valid (Pour point <= Cloud point)")
        else:
            print("Cold-Flow Check                    : Warning (Pour point is usually <= Cloud point)")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def compare_two_lubricants() -> None:
    try:
        name1 = input("Enter name of Lubricant 1: ").strip() or "Lubricant 1"
        v40_1 = float(input(f"  {name1} viscosity at 40°C (cSt): "))
        v100_1 = float(input(f"  {name1} viscosity at 100°C (cSt): "))

        name2 = input("Enter name of Lubricant 2: ").strip() or "Lubricant 2"
        v40_2 = float(input(f"  {name2} viscosity at 40°C (cSt): "))
        v100_2 = float(input(f"  {name2} viscosity at 100°C (cSt): "))

        vi1 = calculate_viscosity_index(v40_1, v100_1)
        vi2 = calculate_viscosity_index(v40_2, v100_2)

        print("\n--- Viscosity Index Comparison ---")
        print(f"{name1}: VI = {vi1:.2f} (Viscosity Ratio = {v40_1/v100_1:.2f})")
        print(f"{name2}: VI = {vi2:.2f} (Viscosity Ratio = {v40_2/v100_2:.2f})")
        if vi1 > vi2:
            print(f"Result: {name1} has a higher Viscosity Index (more stable across temperatures).")
        elif vi2 > vi1:
            print(f"Result: {name2} has a higher Viscosity Index (more stable across temperatures).")
        else:
            print("Result: Both lubricants have the same Viscosity Index.")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def main() -> None:
    while True:
        print("\n=== Assignment 3: Lubricant Property Calculator ===")
        print("1. Calculate & Check Lubricant Properties")
        print("2. Compare Two Lubricants by Viscosity Index")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            analyze_lubricant()
        elif choice == "2":
            compare_two_lubricants()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
