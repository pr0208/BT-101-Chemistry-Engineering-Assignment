# Assignment 2: Boiler Water Treatment and Softening

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Unit II:** Boiler Problems and Softening Methods  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Write a Python program to calculate the theoretical lime ($\text{Ca(OH)}_2$) and soda ($\text{Na}_2\text{CO}_3$) requirements for softening a given volume of hard water containing dissolved calcium and magnesium salts, and provide a menu-driven comparison of Lime-Soda, Zeolite, and Ion Exchange softening methods.

## 2. Chemistry Concept
Hardness-causing salts in boiler feedwater cause scale, sludge, priming, foaming, and caustic embrittlement.
- **Lime-Soda Process:**
  - Lime ($\text{Ca(OH)}_2$, MW = 74) removes temporary calcium hardness (1 eq), temporary magnesium hardness (2 eq), and converts permanent magnesium salts into $\text{Mg(OH)}_2$ (1 eq).
  - Soda ($\text{Na}_2\text{CO}_3$, MW = 106) removes permanent calcium and magnesium hardness (1 eq each).
  - Converting each salt to its $\text{CaCO}_3$ equivalent ($\text{mass} \times \frac{100}{\text{MW}_{\text{salt}}}$):
    $$\text{Lime (mg/L)} = \frac{74}{100}\left[\text{eq}(\text{Ca(HCO}_3)_2) + 2\,\text{eq}(\text{Mg(HCO}_3)_2) + \text{eq}(\text{MgSO}_4) + \text{eq}(\text{MgCl}_2)\right]$$
    $$\text{Soda (mg/L)} = \frac{106}{100}\left[\text{eq}(\text{CaSO}_4) + \text{eq}(\text{CaCl}_2) + \text{eq}(\text{MgSO}_4) + \text{eq}(\text{MgCl}_2)\right]$$
- **Zeolite & Ion Exchange:** Ion-exchange beds replace $\text{Ca}^{2+}/\text{Mg}^{2+}$ with $\text{Na}^+$ (Zeolite) or $\text{H}^+/\text{OH}^-$ (Demineralization) without sludge formation.

## 3. Algorithm
1. Display menu: (1) Calculate Lime-Soda Requirement, (2) Explain & Compare Softening Methods, (3) Exit.
2. For Option 1:
   - Read water volume $V$ (Litres) and concentrations (mg/L) of $\text{Ca(HCO}_3)_2$, $\text{Mg(HCO}_3)_2$, $\text{CaSO}_4$, $\text{CaCl}_2$, $\text{MgSO}_4$, and $\text{MgCl}_2$.
   - Convert each salt to $\text{CaCO}_3$ equivalent and accumulate lime and soda equivalents.
   - Compute Lime (mg/L and g), Soda (mg/L and g), and Total Chemical Requirement (g and kg) for volume $V$.
3. For Option 2:
   - Display sub-menu to inspect the working principle and advantages of Lime-Soda, Zeolite, Ion Exchange, or a side-by-side comparison table.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Main Menu]
    B --> C{Choice?}
    C -->|1: Lime-Soda Calc| D[Input Volume V & Salt Concentrations]
    D --> E[Convert Salts to CaCO3 Equivalents]
    E --> F[Calculate Lime, Soda & Total Chemical Mass]
    F --> G[Display Results in mg/L, g, kg]
    G --> B
    C -->|2: Compare Methods| H[Display Principle, Advantages & Comparison]
    H --> B
    C -->|3: Exit| I([End])
```

## 5. Source Code
See [water_softening.py](./water_softening.py).

## 6. Test Cases & Verified Outputs

| Test Case | Mode | Inputs | Observed Output |
| :--- | :--- | :--- | :--- |
| **Test 1** | Lime-Soda Calc | `V = 10000` L, `Ca(HCO3)2 = 162`, `Mg(HCO3)2 = 73`, `CaSO4 = 68`, `MgSO4 = 60` mg/L | `Lime: 185.00 mg/L (1850.00 g)`<br>`Soda: 106.00 mg/L (1060.00 g)`<br>`Total: 2910.00 g (2.9100 kg)` |
| **Test 2** | Lime-Soda Calc | `V = 5000` L, `CaCl2 = 111`, `MgCl2 = 95` mg/L | `Lime: 74.00 mg/L (370.00 g)`<br>`Soda: 212.00 mg/L (1060.00 g)`<br>`Total: 1430.00 g (1.4300 kg)` |
| **Test 3** | Method Comparison | Menu `2 -> 4` (Compare All Three) | Displays residual hardness (`15-50 ppm`, `~10 ppm`, `< 2 ppm`) and key strengths for all three methods. |

## 7. Conclusion
Accurate chemical dosing prevents boiler scale, improves thermal efficiency, and reduces corrosion in steam-generating plants. Choosing between Lime-Soda, Zeolite, and Ion Exchange depends on boiler operating pressure, feedwater TDS, and plant scale.
