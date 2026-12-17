# Assignment 6: Wavelength to Frequency and Wavenumber Conversion

**Course:** BT-101 Engineering Chemistry (Sem-I)  
**Topic:** IR Spectroscopy  
**Faculty:** Dr. Swati Dubey  
**Submission Date:** 17th December 2026  

---

## 1. Problem Statement
Write a Python program to accept a wavelength in micrometres ($\mu\text{m}$) used in Infrared (IR) spectroscopy and convert it into frequency ($\nu$ in Hz and THz) and wavenumber ($\bar{\nu}$ in $\text{cm}^{-1}$).

## 2. Chemistry Concept
In Infrared (IR) spectroscopy, molecular vibrational transitions are commonly reported in **wavenumber** ($\bar{\nu}$, $\text{cm}^{-1}$), which is directly proportional to energy ($E = h\nu = hc\bar{\nu}$):
- **Frequency:**
  $$\nu = \frac{c}{\lambda}$$
  where $c = 3.0 \times 10^8\text{ m/s}$ and $\lambda\text{ (m)} = \lambda_{\mu\text{m}} \times 10^{-6}$.
- **Wavenumber:**
  $$\bar{\nu} = \frac{1}{\lambda\text{ (cm)}} = \frac{10^4}{\lambda_{\mu\text{m}}}\text{ cm}^{-1}$$

## 3. Algorithm
1. Start and read wavelength $\lambda_{\mu\text{m}}$ in micrometres.
2. Validate $\lambda_{\mu\text{m}} > 0$.
3. Convert $\lambda$ to metres ($\lambda \times 10^{-6}$) and centimetres ($\lambda \times 10^{-4}$).
4. Compute $\nu = 3.0 \times 10^8 / \lambda_{\text{m}}$ (Hz) and $\bar{\nu} = 1 / \lambda_{\text{cm}}$ ($\text{cm}^{-1}$).
5. Display wavelength, frequency (Hz and THz), and wavenumber ($\text{cm}^{-1}$).

## 4. Flowchart
```mermaid
flowchart TD
    A([Start]) --> B[Input Wavelength in um]
    B --> C{Wavelength > 0?}
    C -->|No| D[Display Error Message]
    D --> G([End])
    C -->|Yes| E[Convert to m and cm]
    E --> F["Compute nu = c / lambda_m & nu_bar = 1 / lambda_cm"]
    F --> H[Display Frequency & Wavenumber]
    H --> G
```

## 5. Source Code
See [wavelength_frequency.py](./wavelength_frequency.py).

## 6. Test Cases & Verified Outputs

| Test Case | Input ($\lambda$ in $\mu\text{m}$) | Observed Output |
| :--- | :--- | :--- |
| **Test 1** | `5.88` $\mu\text{m}$ | `Frequency: 5.1020e+13 Hz (51.02 THz)`, `Wavenumber: 1700.68 cm^-1` |
| **Test 2** | `3.00` $\mu\text{m}$ | `Frequency: 1.0000e+14 Hz (100.00 THz)`, `Wavenumber: 3333.33 cm^-1` |
| **Test 3** | `10.00` $\mu\text{m}$ | `Frequency: 3.0000e+13 Hz (30.00 THz)`, `Wavenumber: 1000.00 cm^-1` |

## 7. Conclusion
Converting between wavelength, frequency, and wavenumber enables chemists and engineers to interpret IR spectra, calibrate FTIR instruments, and correlate absorption bands with bond strengths in materials characterization.
