# Assignment 8: IR Functional Group Identification

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Topic:** IR Spectroscopy  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Create a menu-driven Python program using dictionaries/lists of IR absorption frequency ranges to identify probable functional groups from a user-provided IR peak wavenumber ($\text{cm}^{-1}$), and allow viewing the full IR reference table.

## 2. Chemistry Concept
In Infrared (IR) spectroscopy, specific covalent bonds absorb IR radiation at characteristic wavenumbers ($\text{cm}^{-1}$) depending on bond strength and reduced mass:
- $\text{O–H}$ (Alcohol/Phenol): $3200\text{--}3600\text{ cm}^{-1}$
- $\text{C–H}$ (Alkane): $2850\text{--}3000\text{ cm}^{-1}$
- $\text{C=O}$ (Carbonyl): $\sim 1700\text{ cm}^{-1}$ ($1680\text{--}1760\text{ cm}^{-1}$)
- Additional diagnostic bands include $\text{N–H}$ ($3300\text{--}3500$), $\text{C}\equiv\text{N}/\text{C}\equiv\text{C}$ ($2100\text{--}2260$), $\text{C=C}$ ($1600\text{--}1680$), $\text{C–O}$ ($1050\text{--}1300$), and $\text{C–X}$ ($500\text{--}800$).

## 3. Algorithm
1. Store IR absorption ranges (`min`, `max`, `group`, `bond`) in a list of dictionaries.
2. Display menu: (1) Identify Functional Group from IR Peak, (2) Display IR Reference Table, (3) Exit.
3. If Option 1: read wavenumber ($\text{cm}^{-1}$), validate $> 0$, and return all matching ranges where $\text{min} \le \bar{\nu} \le \text{max}$.
4. If Option 2: print the complete IR wavenumber reference table.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Menu]
    B --> C{Choice?}
    C -->|1: Identify Group| D[Input Wavenumber cm^-1]
    D --> E[Search IR_RANGES Dictionary List]
    E --> F{Matches Found?}
    F -->|Yes| G[Display Matching Functional Groups]
    F -->|No| H[Display No Match Found]
    G --> B
    H --> B
    C -->|2: Reference Table| I[Print All IR Ranges]
    I --> B
    C -->|3: Exit| J([End])
```

## 5. Source Code
See [ir_functional_groups.py](./ir_functional_groups.py).

## 6. Test Cases & Verified Outputs

| Test Case | Input ($\text{cm}^{-1}$) | Observed Output |
| :--- | :--- | :--- |
| **Test 1** | `1700` | `1. C=O (Carbonyl: Ketone / Aldehyde / Acid / Ester) \| Range: 1680-1760 cm^-1` |
| **Test 2** | `3400` | `1. O-H (Alcohol / Phenol) \| Range: 3200-3600 cm^-1`<br>`2. N-H (Amine / Amide) \| Range: 3300-3500 cm^-1` |
| **Test 3** | `2920` | `1. C-H (Alkane) \| Range: 2850-3000 cm^-1`<br>`2. O-H (Carboxylic Acid) \| Range: 2500-3300 cm^-1` |

## 7. Conclusion
Automated IR peak matching accelerates functional-group identification in organic synthesis, polymer quality control, and forensic/pharmaceutical analysis.
