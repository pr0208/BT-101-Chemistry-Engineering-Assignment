# Assignment 3: Lubricants and Their Properties

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Unit III:** Lubricants and Lubrication  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Develop a Python program to evaluate lubricating oil properties by calculating the viscosity ratio and Viscosity Index (VI) from kinematic viscosities at $40^\circ\text{C}$ and $100^\circ\text{C}$, validating flash/fire points and cloud/pour points, and comparing two lubricants based on their Viscosity Index.

## 2. Chemistry Concept
- **Viscosity & Viscosity Index (VI):** Viscosity measures internal resistance to flow. Since viscosity decreases as temperature rises, **Viscosity Index** quantifies how stable an oil's viscosity is across temperatures (higher VI = less viscosity change with temperature). Calculated per ASTM D2270 using reference $L$ and $H$ values at $\nu_{100}$:
  $$\text{VI} = \frac{L - U}{L - H} \times 100 \quad (\text{for } U \ge H)$$
  $$\text{VI} = 100 + \frac{10^N - 1}{0.00715}, \quad N = \frac{\log_{10} H - \log_{10} U}{\log_{10} Y} \quad (\text{for } U < H)$$
- **Flash Point & Fire Point:** Flash point is the lowest temperature at which oil vapors ignite momentarily; fire point is the temperature at which vapors burn continuously for at least 5 seconds (always higher than flash point).
- **Cloud Point & Pour Point:** Cloud point is where wax crystals first appear upon cooling; pour point is the lowest temperature at which the oil still flows.

## 3. Algorithm
1. Display menu: (1) Calculate & Check Lubricant Properties, (2) Compare Two Lubricants by VI, (3) Exit.
2. In Option 1:
   - Input $\nu_{40}$, $\nu_{100}$, flash point, fire point, cloud point, and pour point.
   - Compute $\text{Viscosity Ratio} = \nu_{40} / \nu_{100}$ and interpolate $(L, H)$ from the ASTM D2270 table to compute VI.
   - Verify $\text{Fire Point} > \text{Flash Point}$ and $\text{Pour Point} \le \text{Cloud Point}$.
3. In Option 2:
   - Input $\nu_{40}$ and $\nu_{100}$ for two oils, compute VI for each, and report which lubricant has higher thermal viscosity stability.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Display Menu]
    B --> C{Choice?}
    C -->|1: Single Lubricant| D[Input nu40, nu100, Flash, Fire, Cloud, Pour]
    D --> E[Compute Viscosity Ratio & ASTM D2270 VI]
    E --> F[Validate Fire > Flash & Pour <= Cloud]
    F --> G[Display Property Report]
    G --> B
    C -->|2: Compare Two Oils| H[Input nu40, nu100 for Oil 1 & Oil 2]
    H --> I[Compute VI1 and VI2]
    I --> J[Identify Higher VI Lubricant]
    J --> B
    C -->|3: Exit| K([End])
```

## 5. Source Code
See [lubricant_properties.py](./lubricant_properties.py).

## 6. Test Cases & Verified Outputs

| Test Case | Mode | Inputs | Observed Output |
| :--- | :--- | :--- | :--- |
| **Test 1** | Single Oil | `nu40=90`, `nu100=10`, `Flash=210`, `Fire=235`, `Cloud=-5`, `Pour=-12` | `Viscosity Ratio: 9.00`, `VI: 50.30`, `Fire vs Flash: Valid`, `Cold-Flow: Valid` |
| **Test 2** | Single Oil | `nu40=60`, `nu100=10`, `Flash=240`, `Fire=265`, `Cloud=-20`, `Pour=-35` | `Viscosity Ratio: 6.00`, `VI: 119.95`, `Fire vs Flash: Valid`, `Cold-Flow: Valid` |
| **Test 3** | Compare Two | `SAE 10W-30 (68, 10.5)` vs `Monograde SAE 30 (105, 11.0)` | `SAE 10W-30: VI = 112.44` vs `SAE 30: VI = 54.76` -> `SAE 10W-30 has a higher Viscosity Index` |

## 7. Conclusion
Evaluating viscosity index alongside thermal (flash/fire) and cold-flow (cloud/pour) limits ensures engineers select lubricants that maintain hydrodynamic film thickness across extreme operating temperatures without fire hazards or cold-start starvation.
