# Assignment 1: Water Analysis and Hardness Calculation

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Unit I:** Water Chemistry  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Develop a Python program to calculate the total hardness of a water sample in ppm (mg/L) as $\text{CaCO}_3$ using EDTA titration data, classify the water sample based on its hardness level, and compute the percentage contributions of temporary and permanent hardness when both values are given.

## 2. Chemistry Concept
Water hardness is caused by dissolved multivalent cations, primarily $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$.
- **Complexometric Titration (EDTA Method):** Ethylenediaminetetraacetic acid (EDTA) forms stable 1:1 chelate complexes with $\text{Ca}^{2+}$ and $\text{Mg}^{2+}$ ions at pH 9–10 (maintained by an $\text{NH}_4\text{OH}/\text{NH}_4\text{Cl}$ buffer) using Eriochrome Black T (EBT) as an indicator.
- **Formula:**
  $$\text{Total Hardness (mg/L as CaCO}_3\text{)} = \frac{V \times M \times 100000}{S}$$
  where $V$ is the volume of EDTA consumed (mL), $M$ is the molarity of EDTA (mol/L), $S$ is the volume of the water sample (mL), and $100000 = 100\text{ g/mol (CaCO}_3\text{)} \times 1000\text{ mg/g}$.
- **Temporary vs. Permanent Hardness:** Temporary hardness (carbonate/bicarbonate) can be removed by boiling, whereas permanent hardness (chlorides/sulfates) requires chemical softening.

## 3. Algorithm
1. Start the program and display the menu: (1) EDTA Hardness Calculation, (2) Temporary/Permanent Percentage, (3) Exit.
2. If Option 1 is selected:
   - Read sample volume $S$ (mL), EDTA volume $V$ (mL), and EDTA molarity $M$ (mol/L).
   - Validate $S > 0$, $V \ge 0$, $M \ge 0$.
   - Compute $\text{Hardness} = (V \times M \times 100000) / S$.
   - Classify hardness: Soft ($\le 60$), Moderately Hard ($61\text{--}120$), Hard ($121\text{--}180$), or Very Hard ($> 180$ mg/L).
   - Display total hardness and category.
3. If Option 2 is selected:
   - Read temporary hardness and permanent hardness (mg/L).
   - Compute $\text{Total} = \text{Temp} + \text{Perm}$, $\% \text{Temp} = (\text{Temp} / \text{Total}) \times 100$, and $\% \text{Perm} = (\text{Perm} / \text{Total}) \times 100$.
   - Display both percentages.
4. Repeat until Exit is chosen.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Menu]
    B --> C{Choice?}
    C -->|1: EDTA Titration| D[Input S, V, M]
    D --> E["Hardness = (V * M * 100000) / S"]
    E --> F[Classify Water Hardness]
    F --> G[Display Hardness & Category]
    G --> B
    C -->|2: Hardness %| H[Input Temp & Perm Hardness]
    H --> I[Compute Total, %Temp, %Perm]
    I --> J[Display Percentages]
    J --> B
    C -->|3: Exit| K([End])
```

## 5. Source Code
See [water_hardness.py](./water_hardness.py).

## 6. Test Cases & Verified Outputs

| Test Case | Mode | Inputs | Observed Output |
| :--- | :--- | :--- | :--- |
| **Test 1** | EDTA Titration | `S = 50` mL, `V = 2.5` mL, `M = 0.01` mol/L | `Total Hardness : 50.00 mg/L (ppm) as CaCO3`<br>`Category : Soft Water (0 - 60 mg/L)` |
| **Test 2** | EDTA Titration | `S = 50` mL, `V = 15.0` mL, `M = 0.01` mol/L | `Total Hardness : 300.00 mg/L (ppm) as CaCO3`<br>`Category : Very Hard Water (> 180 mg/L)` |
| **Test 3** | Hardness % | `Temporary = 120` mg/L, `Permanent = 80` mg/L | `Total Hardness : 200.00 mg/L as CaCO3`<br>`Temporary Hardness : 60.00%`<br>`Permanent Hardness : 40.00%` |

## 7. Conclusion
Automating EDTA titration calculations eliminates manual arithmetic errors and enables rapid water quality assessment. In engineering, accurate hardness measurement is essential for preventing scale formation in industrial boilers, heat exchangers, and municipal water distribution systems.
