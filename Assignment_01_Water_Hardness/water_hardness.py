"""
BT-101 Engineering Chemistry - Programming Assignment No. 1
Unit I: Water Chemistry
Title: Water Quality Analysis Program (EDTA Titration & Hardness Contribution)
"""


def classify_hardness(hardness_ppm: float) -> str:
    """Return water hardness category based on CaCO3 equivalent in mg/L (ppm)."""
    if hardness_ppm <= 60:
        return "Soft Water (0 - 60 mg/L)"
    if hardness_ppm <= 120:
        return "Moderately Hard Water (61 - 120 mg/L)"
    if hardness_ppm <= 180:
        return "Hard Water (121 - 180 mg/L)"
    return "Very Hard Water (> 180 mg/L)"


def calculate_edta_hardness(sample_volume_ml: float, edta_volume_ml: float, edta_molarity: float) -> float:
    """
    Calculate total hardness in mg/L (ppm) as CaCO3.
    Formula: Hardness = (V * M * 100000) / S
    """
    if sample_volume_ml <= 0:
        raise ValueError("Volume of water sample (S) must be greater than 0.")
    if edta_volume_ml < 0 or edta_molarity < 0:
        raise ValueError("Volume and molarity of EDTA cannot be negative.")
    return (edta_volume_ml * edta_molarity * 100000.0) / sample_volume_ml


def calculate_hardness_percentages(temp_hardness: float, perm_hardness: float) -> tuple[float, float, float]:
    """Calculate total hardness and percentage contributions of temporary and permanent hardness."""
    if temp_hardness < 0 or perm_hardness < 0:
        raise ValueError("Hardness values cannot be negative.")
    total = temp_hardness + perm_hardness
    if total == 0:
        raise ValueError("Total hardness cannot be zero when computing percentages.")
    temp_pct = (temp_hardness / total) * 100.0
    perm_pct = (perm_hardness / total) * 100.0
    return total, temp_pct, perm_pct


def run_edta_mode() -> None:
    try:
        s = float(input("Enter volume of water sample S (mL): "))
        v = float(input("Enter volume of EDTA consumed V (mL): "))
        m = float(input("Enter molarity of EDTA M (mol/L): "))
        hardness = calculate_edta_hardness(s, v, m)
        category = classify_hardness(hardness)
        print("\n--- Water Hardness Result ---")
        print(f"Total Hardness : {hardness:.2f} mg/L (ppm) as CaCO3")
        print(f"Category       : {category}")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def run_percentage_mode() -> None:
    try:
        temp_h = float(input("Enter temporary hardness (mg/L as CaCO3): "))
        perm_h = float(input("Enter permanent hardness (mg/L as CaCO3): "))
        total, temp_pct, perm_pct = calculate_hardness_percentages(temp_h, perm_h)
        print("\n--- Hardness Contribution ---")
        print(f"Total Hardness     : {total:.2f} mg/L as CaCO3")
        print(f"Temporary Hardness : {temp_pct:.2f}%")
        print(f"Permanent Hardness : {perm_pct:.2f}%")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def main() -> None:
    while True:
        print("\n=== Assignment 1: Water Quality Analysis ===")
        print("1. Calculate Total Hardness (EDTA Titration)")
        print("2. Calculate Temporary & Permanent Hardness Percentage")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            run_edta_mode()
        elif choice == "2":
            run_percentage_mode()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
