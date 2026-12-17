# Assignment 7: Beer-Lambert Law Calculator (UV Spectroscopy)

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Topic:** UV-Visible Spectroscopy  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Develop a Python program to calculate the molar concentration ($c$) of an absorbing species in solution using the Beer-Lambert Law, given absorbance ($A$), molar absorptivity ($\varepsilon$), and optical path length ($l$).

## 2. Chemistry Concept
The **Beer-Lambert Law** relates the attenuation of monochromatic light to the properties of the absorbing medium:
$$A = \varepsilon \, c \, l \implies c = \frac{A}{\varepsilon \, l}$$
where:
- $A$ = Absorbance (dimensionless, $\log_{10}(I_0 / I)$)
- $\varepsilon$ = Molar absorptivity ($\text{L mol}^{-1}\text{cm}^{-1}$)
- $c$ = Molar concentration ($\text{mol/L}$)
- $l$ = Path length of the cuvette ($\text{cm}$)

## 3. Algorithm
1. Start and read absorbance $A$, molar absorptivity $\varepsilon$, and path length $l$.
2. Validate $A \ge 0$, $\varepsilon > 0$, and $l > 0$.
3. Compute $c = A / (\varepsilon \times l)$ in $\text{mol/L}$ (and $\text{mmol/L}$).
4. Display the inputs and calculated concentration.

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Input A, epsilon, l]
    B --> C{A >= 0, eps > 0, l > 0?}
    C -->|No| D[Display Input Error]
    D --> G([End])
    C -->|Yes| E["Compute c = A / (epsilon * l)"]
    E --> F[Display Concentration in mol/L and mmol/L]
    F --> G
```

## 5. Source Code
See [beer_lambert.py](./beer_lambert.py).

## 6. Test Cases & Verified Outputs

| Test Case | Inputs | Observed Output |
| :--- | :--- | :--- |
| **Test 1** | `A = 0.75`, `eps = 15000`, `l = 1.0` | `Concentration (c): 5.000000e-05 mol/L (0.0500 mmol/L)` |
| **Test 2** | `A = 1.20`, `eps = 24000`, `l = 1.0` | `Concentration (c): 5.000000e-05 mol/L (0.0500 mmol/L)` |
| **Test 3** | `A = 0.45`, `eps = 900`, `l = 2.0` | `Concentration (c): 2.500000e-04 mol/L (0.2500 mmol/L)` |

## 7. Conclusion
The Beer-Lambert Law forms the basis of quantitative UV-Vis spectrophotometry used in pharmaceutical assays, water pollutant monitoring, clinical diagnostics, and chemical process control.
