# Assignment 4: Polymer Classification and Identification

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Unit IV:** Polymer and Polymerization  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Develop a menu-driven Python program to classify commonly used engineering polymers (PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester, Phenol-formaldehyde resin, Urea-formaldehyde resin, Buna-N, and Buna-S) as thermoplastic, thermosetting, or elastomer, display their monomers, properties, and applications, and separately identify biodegradable polymers.

## 2. Chemistry Concept
- **Thermoplastics:** Linear or slightly branched chains held by weak intermolecular forces; soften on heating and can be remolded (e.g., PVC, PMMA, Teflon, Nylon-6, Nylon-6,6, Polyester).
- **Thermosetting Polymers:** Heavily cross-linked 3D network polymers that harden irreversibly on heating (e.g., Phenol-formaldehyde/Bakelite, Urea-formaldehyde resin).
- **Elastomers:** Polymers with weak intermolecular forces and light cross-linking (vulcanization) that exhibit high elasticity (e.g., Buna-N, Buna-S).
- **Biodegradable Polymers:** Polymers degraded by microorganisms and enzymes into harmless products (e.g., PHBV, PLA, Nylon-2-Nylon-6).

## 3. Algorithm
1. Store polymer records in a dictionary containing classification, biodegradability flag, monomers, properties, and applications, plus common aliases.
2. Display menu: (1) Identify Polymer by Name, (2) List All Polymers, (3) Identify Biodegradable Polymers Separately, (4) Exit.
3. Normalize user input to lowercase and resolve aliases; if found, print full details; otherwise prompt to list all polymers.
4. For Option 3, filter and display only polymers where `biodegradable == True`.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Menu]
    B --> C{Choice?}
    C -->|1: Lookup| D[Input Polymer Name & Normalize]
    D --> E{Found in Database?}
    E -->|Yes| F[Display Classification, Monomers, Properties, Applications]
    E -->|No| G[Show Not Found Message]
    F --> B
    G --> B
    C -->|2: List All| H[Display All Polymers Summary]
    H --> B
    C -->|3: Biodegradable| I[Filter & Display Biodegradable Polymers]
    I --> B
    C -->|4: Exit| J([End])
```

## 5. Source Code
See [polymer_identification.py](./polymer_identification.py).

## 6. Test Cases & Verified Outputs

| Test Case | Mode | Inputs | Observed Output |
| :--- | :--- | :--- | :--- |
| **Test 1** | Lookup | `PVC` | `Classification: Thermoplastic`, `Biodegradable: No`, `Monomer: Vinyl chloride (CH2=CH-Cl)` |
| **Test 2** | Lookup (Alias) | `Bakelite` | `Phenol-Formaldehyde Resin (Bakelite)`, `Classification: Thermosetting`, `Monomers: Phenol + Formaldehyde` |
| **Test 3** | Biodegradable Filter | Menu `3` | Lists `PHBV`, `PLA`, and `Nylon-2-Nylon-6` with monomers, properties, and medical/packaging applications. |

## 7. Conclusion
Systematic polymer classification links molecular structure (linear vs. cross-linked) to thermal and mechanical behavior, guiding material selection in piping, electrical insulation, automotive tires, and sustainable biodegradable packaging.
