"""
BT-101 Engineering Chemistry - Programming Assignment No. 4
Unit IV: Polymer and Polymerization
Title: Polymer Classification and Identification System (with Biodegradable Polymer Filter)
"""

POLYMERS = {
    "pvc": {
        "name": "PVC (Polyvinyl Chloride)",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Vinyl chloride (CH2=CH-Cl)",
        "properties": "Rigid or flexible (with plasticizers), flame-retardant, chemical and moisture resistant.",
        "applications": "Water pipes, electrical cable insulation, window frames, flooring, and medical tubing.",
    },
    "pmma": {
        "name": "PMMA (Polymethyl Methacrylate / Plexiglass)",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Methyl methacrylate (CH2=C(CH3)-COOCH3)",
        "properties": "High optical clarity (~92% light transmission), shatter-resistant, UV and weather resistant.",
        "applications": "Aircraft canopies, lenses, signboards, aquariums, and dental/optical implants.",
    },
    "teflon": {
        "name": "Teflon (PTFE - Polytetrafluoroethylene)",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Tetrafluoroethylene (CF2=CF2)",
        "properties": "Extremely low friction, chemically inert, high thermal stability (up to 260°C), non-stick.",
        "applications": "Non-stick cookware, chemical-resistant gaskets, seals, bearings, and wire insulation.",
    },
    "nylon-6": {
        "name": "Nylon-6",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Caprolactam (ring-opening polymerization)",
        "properties": "High tensile strength, abrasion resistance, toughness, and good elasticity.",
        "applications": "Tire cords, ropes, gears, bearings, carpets, and textile fibers.",
    },
    "nylon-6,6": {
        "name": "Nylon-6,6",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Hexamethylenediamine + Adipic acid",
        "properties": "High melting point (~265°C), high mechanical strength, rigid, and wear resistant.",
        "applications": "Parachutes, automotive parts, mechanical gears, bristles, and industrial textiles.",
    },
    "polyester": {
        "name": "Polyester (PET / Terylene)",
        "category": "Thermoplastic",
        "biodegradable": False,
        "monomers": "Ethylene glycol + Terephthalic acid (or Dimethyl terephthalate)",
        "properties": "Crease resistant, strong, moisture resistant, and recyclable.",
        "applications": "Beverage bottles, clothing fabrics, magnetic recording tapes, and packaging films.",
    },
    "phenol-formaldehyde resin": {
        "name": "Phenol-Formaldehyde Resin (Bakelite)",
        "category": "Thermosetting",
        "biodegradable": False,
        "monomers": "Phenol + Formaldehyde",
        "properties": "Hard, rigid, heat resistant, non-conducting (excellent electrical insulator), infusible.",
        "applications": "Electrical switches, plug sockets, cookware handles, telephone casings, and laminates.",
    },
    "urea-formaldehyde resin": {
        "name": "Urea-Formaldehyde Resin",
        "category": "Thermosetting",
        "biodegradable": False,
        "monomers": "Urea + Formaldehyde",
        "properties": "Hard, colorless/translucent, scratch resistant, good adhesive and dielectric strength.",
        "applications": "Plywood adhesives, unbreakable tableware, electrical fittings, and decorative laminates.",
    },
    "buna-n": {
        "name": "Buna-N (Nitrile Rubber)",
        "category": "Elastomer (Thermosetting upon vulcanization)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Acrylonitrile",
        "properties": "Excellent resistance to oils, fuels, solvents, and abrasion.",
        "applications": "Fuel hoses, oil seals, O-rings, gaskets, and protective gloves.",
    },
    "buna-s": {
        "name": "Buna-S (SBR - Styrene-Butadiene Rubber)",
        "category": "Elastomer (Thermosetting upon vulcanization)",
        "biodegradable": False,
        "monomers": "1,3-Butadiene + Styrene",
        "properties": "High abrasion resistance, good load-bearing capacity, tough when vulcanized.",
        "applications": "Automobile tires, conveyor belts, shoe soles, and floor tiles.",
    },
    # Biodegradable polymers (Additional Task)
    "phbv": {
        "name": "PHBV (Poly-beta-hydroxybutyrate-co-beta-hydroxyvalerate)",
        "category": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "3-Hydroxybutanoic acid + 3-Hydroxypentanoic acid",
        "properties": "Biocompatible, microbially degradable, flexible, and non-toxic.",
        "applications": "Controlled drug delivery capsules, surgical sutures, and biodegradable packaging.",
    },
    "pla": {
        "name": "PLA (Polylactic Acid)",
        "category": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Lactic acid (or Lactide)",
        "properties": "Derived from renewable starch/sugarcane, compostable, rigid, good printability.",
        "applications": "3D printing filament, biodegradable food containers, and medical implants.",
    },
    "nylon-2-nylon-6": {
        "name": "Nylon-2-Nylon-6",
        "category": "Thermoplastic (Biodegradable)",
        "biodegradable": True,
        "monomers": "Glycine (NH2-CH2-COOH) + Aminocaproic acid",
        "properties": "Alternating polyamide copolymer, enzymatically biodegradable.",
        "applications": "Dissolvable surgical sutures and eco-friendly packaging.",
    },
}

ALIASES = {
    "bakelite": "phenol-formaldehyde resin",
    "pf resin": "phenol-formaldehyde resin",
    "uf resin": "urea-formaldehyde resin",
    "ptfe": "teflon",
    "pet": "polyester",
    "terylene": "polyester",
    "sbr": "buna-s",
    "nitrile rubber": "buna-n",
    "nylon 6": "nylon-6",
    "nylon 6,6": "nylon-6,6",
    "nylon 66": "nylon-6,6",
}


def display_polymer(info: dict) -> None:
    print(f"\n--- {info['name']} ---")
    print(f"Classification : {info['category']}")
    print(f"Biodegradable  : {'Yes' if info['biodegradable'] else 'No'}")
    print(f"Monomer(s)     : {info['monomers']}")
    print(f"Properties     : {info['properties']}")
    print(f"Applications   : {info['applications']}")


def lookup_polymer() -> None:
    query = input("Enter polymer name (e.g., PVC, Teflon, Nylon-6,6, PHBV): ").strip().lower()
    key = ALIASES.get(query, query)
    if key in POLYMERS:
        display_polymer(POLYMERS[key])
    else:
        print(f"Polymer '{query}' not found. Try option 2 to view all available polymers.")


def list_all_polymers() -> None:
    print("\n--- Available Polymers ---")
    for idx, info in enumerate(POLYMERS.values(), 1):
        bio = "Biodegradable" if info["biodegradable"] else "Non-biodegradable"
        print(f"{idx:>2}. {info['name']} [{info['category']} | {bio}]")


def list_biodegradable_polymers() -> None:
    print("\n--- Biodegradable Polymers ---")
    for info in POLYMERS.values():
        if info["biodegradable"]:
            display_polymer(info)


def main() -> None:
    while True:
        print("\n=== Assignment 4: Polymer Identification System ===")
        print("1. Identify Polymer by Name")
        print("2. List All Polymers")
        print("3. Identify Biodegradable Polymers Separately")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()
        if choice == "1":
            lookup_polymer()
        elif choice == "2":
            list_all_polymers()
        elif choice == "3":
            list_biodegradable_polymers()
        elif choice == "4":
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Please enter 1-4.")


if __name__ == "__main__":
    main()
