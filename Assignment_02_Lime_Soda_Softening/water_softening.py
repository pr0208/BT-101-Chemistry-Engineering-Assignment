"""
BT-101 Engineering Chemistry - Programming Assignment No. 2
Unit II: Boiler Problems and Softening Methods
Title: Calculation of Water Softening Requirements (Lime-Soda Process) & Method Comparison
"""

# Molecular weights (g/mol)
MW_CACO3 = 100.0
MW_LIME = 74.0   # Ca(OH)2
MW_SODA = 106.0  # Na2CO3

# Salt molecular weights and stoichiometric multipliers for (Lime, Soda)
SALT_FACTORS = {
    "Ca(HCO3)2": {"mw": 162.0, "lime_eq": 1, "soda_eq": 0},
    "Mg(HCO3)2": {"mw": 146.0, "lime_eq": 2, "soda_eq": 0},
    "CaSO4":     {"mw": 136.0, "lime_eq": 0, "soda_eq": 1},
    "CaCl2":     {"mw": 111.0, "lime_eq": 0, "soda_eq": 1},
    "MgSO4":     {"mw": 120.0, "lime_eq": 1, "soda_eq": 1},
    "MgCl2":     {"mw": 95.0,  "lime_eq": 1, "soda_eq": 1},
}

SOFTENING_METHODS = {
    "1": {
        "name": "Lime-Soda Process",
        "principle": (
            "Soluble calcium and magnesium salts are chemically converted into insoluble "
            "precipitates (CaCO3 and Mg(OH)2) by adding calculated amounts of hydrated lime "
            "[Ca(OH)2] and soda ash [Na2CO3], followed by sedimentation and filtration."
        ),
        "advantages": [
            "Economical for treating large volumes of hard water.",
            "Reduces dissolved solids along with hardness.",
            "Removes iron, manganese, and suspended impurities; alkaline pH inhibits corrosion.",
        ],
    },
    "2": {
        "name": "Zeolite (Permutit) Process",
        "principle": (
            "Hard water is passed through a bed of hydrated sodium aluminosilicate (Na2Z). "
            "Ca2+ and Mg2+ ions in water exchange with Na+ ions of the zeolite bed to form "
            "CaZ and MgZ. The exhausted bed is regenerated using a 10% NaCl brine solution."
        ),
        "advantages": [
            "Produces very soft water (residual hardness ~10 ppm).",
            "Compact apparatus with no sludge formation.",
            "Simple operation and easy regeneration using common salt (NaCl).",
        ],
    },
    "3": {
        "name": "Ion Exchange (Demineralization) Process",
        "principle": (
            "Water passes sequentially through cation-exchange (R-H+) and anion-exchange "
            "(R'-OH-) synthetic resin columns. Cations are exchanged for H+ and anions for "
            "OH-, which combine to form pure H2O, removing all ionic impurities."
        ),
        "advantages": [
            "Produces ultra-pure demineralized water (< 2 ppm hardness), ideal for high-pressure boilers.",
            "Removes both cationic and anionic impurities completely.",
            "Suitable for acidic or alkaline waters; resins are regenerable with acid and alkali.",
        ],
    },
}


def calculate_lime_soda(volume_liters: float, salts_mg_per_l: dict[str, float]) -> dict[str, float]:
    """Compute theoretical lime, soda, and total chemical requirements."""
    if volume_liters <= 0:
        raise ValueError("Volume of water must be greater than 0 litres.")

    lime_caco3_eq = 0.0
    soda_caco3_eq = 0.0

    for salt, amount in salts_mg_per_l.items():
        if amount < 0:
            raise ValueError(f"Quantity of {salt} cannot be negative.")
        info = SALT_FACTORS[salt]
        eq = amount * (MW_CACO3 / info["mw"])
        lime_caco3_eq += eq * info["lime_eq"]
        soda_caco3_eq += eq * info["soda_eq"]

    lime_mg_l = (MW_LIME / MW_CACO3) * lime_caco3_eq
    soda_mg_l = (MW_SODA / MW_CACO3) * soda_caco3_eq

    lime_total_g = (lime_mg_l * volume_liters) / 1000.0
    soda_total_g = (soda_mg_l * volume_liters) / 1000.0
    total_chem_g = lime_total_g + soda_total_g

    return {
        "lime_mg_l": lime_mg_l,
        "soda_mg_l": soda_mg_l,
        "lime_g": lime_total_g,
        "soda_g": soda_total_g,
        "total_g": total_chem_g,
    }


def run_lime_soda_calculator() -> None:
    try:
        volume = float(input("Enter volume of water to be treated (Litres): "))
        salts: dict[str, float] = {}
        print("Enter concentration of each salt in mg/L (ppm) [press Enter for 0]:")
        for salt in SALT_FACTORS:
            raw = input(f"  {salt} (mg/L): ").strip()
            salts[salt] = float(raw) if raw else 0.0

        res = calculate_lime_soda(volume, salts)
        print("\n--- Lime-Soda Chemical Requirement ---")
        print(f"Theoretical Lime [Ca(OH)2] : {res['lime_mg_l']:.2f} mg/L  | Total: {res['lime_g']:.2f} g ({res['lime_g']/1000:.4f} kg)")
        print(f"Theoretical Soda [Na2CO3]  : {res['soda_mg_l']:.2f} mg/L  | Total: {res['soda_g']:.2f} g ({res['soda_g']/1000:.4f} kg)")
        print(f"Total Chemical Requirement : {res['total_g']:.2f} g ({res['total_g']/1000:.4f} kg)")
    except ValueError as exc:
        print(f"Input Error: {exc}")


def run_method_comparison() -> None:
    while True:
        print("\n--- Water Softening Methods ---")
        print("1. Lime-Soda Process")
        print("2. Zeolite Process")
        print("3. Ion Exchange Process")
        print("4. Compare All Three Methods")
        print("5. Back to Main Menu")
        sub = input("Select an option (1-5): ").strip()

        if sub in SOFTENING_METHODS:
            m = SOFTENING_METHODS[sub]
            print(f"\n[{m['name']}]")
            print(f"Working Principle: {m['principle']}")
            print("Major Advantages:")
            for idx, adv in enumerate(m["advantages"], 1):
                print(f"  {idx}. {adv}")
        elif sub == "4":
            print("\n--- Comparison of Water Softening Methods ---")
            print(f"{'Method':<22} | {'Residual Hardness':<18} | {'Key Strength'}")
            print("-" * 78)
            print(f"{'Lime-Soda':<22} | {'15 - 50 ppm':<18} | {'Economical for large scale; reduces TDS'}")
            print(f"{'Zeolite (Permutit)':<22} | {'~10 ppm':<18} | {'Compact, no sludge, brine regeneration'}")
            print(f"{'Ion Exchange':<22} | {'< 2 ppm':<18} | {'Demineralized water for high-pressure boilers'}")
        elif sub == "5":
            break
        else:
            print("Invalid option. Please choose 1-5.")


def main() -> None:
    while True:
        print("\n=== Assignment 2: Boiler Water Treatment & Softening ===")
        print("1. Calculate Lime-Soda Requirement")
        print("2. Explain & Compare Softening Methods")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()
        if choice == "1":
            run_lime_soda_calculator()
        elif choice == "2":
            run_method_comparison()
        elif choice == "3":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
