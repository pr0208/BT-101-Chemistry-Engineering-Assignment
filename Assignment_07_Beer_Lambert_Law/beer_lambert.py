"""
BT-101 Engineering Chemistry - Programming Assignment No. 7
UV Spectroscopy
Title: Beer-Lambert Law Calculator (Concentration from Absorbance)
"""


def calculate_concentration(absorbance: float, molar_absorptivity: float, path_length_cm: float) -> float:
    """
    Calculate molar concentration using Beer-Lambert Law:
      A = epsilon * c * l  =>  c = A / (epsilon * l)
    """
    if absorbance < 0:
        raise ValueError("Absorbance (A) cannot be negative.")
    if molar_absorptivity <= 0:
        raise ValueError("Molar absorptivity (epsilon) must be greater than 0.")
    if path_length_cm <= 0:
        raise ValueError("Path length (l) must be greater than 0 cm.")
    return absorbance / (molar_absorptivity * path_length_cm)


def main() -> None:
    print("=== Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy) ===")
    try:
        a = float(input("Enter Absorbance (A): "))
        eps = float(input("Enter Molar Absorptivity epsilon (L mol^-1 cm^-1): "))
        length = float(input("Enter Path Length l (cm): "))
        conc = calculate_concentration(a, eps, length)
        print("\n--- Beer-Lambert Law Result ---")
        print(f"Absorbance (A)              : {a:.4f}")
        print(f"Molar Absorptivity (eps)    : {eps:.2f} L mol^-1 cm^-1")
        print(f"Path Length (l)             : {length:.2f} cm")
        print(f"Concentration (c)           : {conc:.6e} mol/L ({conc * 1000:.4f} mmol/L)")
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
