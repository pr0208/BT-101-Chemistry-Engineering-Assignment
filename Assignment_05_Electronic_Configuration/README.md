# Assignment 5: Periodic Properties and Electronic Configuration

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Unit VII:** Periodic Properties  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Write a Python program to accept an atomic number $Z$ ($1 \le Z \le 118$), determine its ground-state electronic configuration using the Aufbau principle (accounting for standard half-filled/full-filled exceptions), identify its period, block, valence electrons, and classification (representative, transition, or inner-transition), and display a reference database of the first 20 elements.

## 2. Chemistry Concept
- **Aufbau Principle:** Electrons fill atomic orbitals in order of increasing $(n + l)$ energy: $1s < 2s < 2p < 3s < 3p < 4s < 3d < 4p < 5s < 4d < 5p < 6s < 4f < 5d < 6p < 7s < 5f < 6d < 7p$.
- **Exceptions (e.g., Cr $Z=24$, Cu $Z=29$):** Extra stability of half-filled ($d^5$) and completely filled ($d^{10}$) subshells causes one $s$ electron to shift to the $d$ subshell.
- **Periodic Classification:**
  - **Period** = highest principal quantum number ($n$).
  - **Block** = subshell receiving the differentiating electron ($s, p, d, f$).
  - **Representative ($s, p$-block)**, **Transition ($d$-block)**, **Inner-Transition ($f$-block)**.

## 3. Algorithm
1. Display menu: (1) Analyze Element by Atomic Number, (2) Display First 20 Elements Database, (3) Exit.
2. For Option 1:
   - Read atomic number $Z$ ($1 \le Z \le 118$).
   - Fill orbitals in Aufbau order until $Z$ electrons are placed; apply exception overrides if $Z \in \{24, 29, 41, 42, 44, 45, 46, 47, 78, 79\}$.
   - Determine period ($\max n$), block, valence electrons, and element class.
3. For Option 2:
   - Iterate over $Z=1\dots 20$ and print atomic number, symbol, name, configuration, and valence electrons.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Menu]
    B --> C{Choice?}
    C -->|1: Single Element| D[Input Atomic Number Z]
    D --> E[Fill Subshells via Aufbau Order]
    E --> F[Apply Stability Exceptions if Applicable]
    F --> G[Determine Period, Block, Valence e-, Class]
    G --> H[Display Results]
    H --> B
    C -->|2: First 20 DB| I[Loop Z = 1 to 20 & Print Table]
    I --> B
    C -->|3: Exit| J([End])
```

## 5. Source Code
See [electronic_configuration.py](./electronic_configuration.py).

## 6. Test Cases & Verified Outputs

| Test Case | Mode | Inputs | Observed Output |
| :--- | :--- | :--- | :--- |
| **Test 1** | Single Element | `Z = 6` (Carbon) | `1s^2 2s^2 2p^2`, `Period: 2`, `p-block`, `Valence: 4`, `Representative Element` |
| **Test 2** | Single Element | `Z = 29` (Copper) | `1s^2 2s^2 2p^6 3s^2 3p^6 4s^1 3d^10`, `Period: 4`, `d-block`, `Valence: 11`, `Transition Element` |
| **Test 3** | First 20 DB | Menu `2` | Prints formatted table for `Z=1 (H)` through `Z=20 (Ca)` with symbols, configurations, and valence electrons. |

## 7. Conclusion
Electronic configuration governs chemical bonding, valency, ionization energy, and magnetic/catalytic behavior—key principles used in semiconductor doping, alloy design, and catalyst selection.
