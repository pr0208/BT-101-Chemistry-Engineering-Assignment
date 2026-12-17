"""
BT-101 Engineering Chemistry - Programming Assignment No. 6
Spectroscopy (IR Spectroscopy)
Title: Wavelength to Frequency and Wavenumber Conversion
"""

SPEED_OF_LIGHT_M_S = 3.0e8  # m/s


def convert_wavelength(wavelength_um: float) -> tuple[float, float, float]:
    """
    Convert wavelength in micrometres (um) to:
      - frequency (Hz): nu = c / lambda
      - frequency (THz)
      - wavenumber (cm^-1): nu_bar = 1 / lambda_cm = 10^4 / lambda_um
    """
    if wavelength_um <= 0:
        raise ValueError("Wavelength must be greater than 0 micrometres.")

    wavelength_m = wavelength_um * 1e-6
    wavelength_cm = wavelength_um * 1e-4

    frequency_hz = SPEED_OF_LIGHT_M_S / wavelength_m
    frequency_thz = frequency_hz * 1e-12
    wavenumber_cm_inv = 1.0 / wavelength_cm
    return frequency_hz, frequency_thz, wavenumber_cm_inv


def main() -> None:
    print("=== Assignment 6: Wavelength to Frequency & Wavenumber Converter ===")
    try:
        wavelength_um = float(input("Enter wavelength in micrometres (um): "))
        freq_hz, freq_thz, wavenumber = convert_wavelength(wavelength_um)
        print("\n--- IR Spectroscopy Conversion Result ---")
        print(f"Wavelength (lambda)    : {wavelength_um:.4f} um ({wavelength_um * 1e-6:.4e} m)")
        print(f"Frequency (nu)         : {freq_hz:.4e} Hz ({freq_thz:.2f} THz)")
        print(f"Wavenumber (nu_bar)    : {wavenumber:.2f} cm^-1")
    except ValueError as exc:
        print(f"Input Error: {exc}")


if __name__ == "__main__":
    main()
