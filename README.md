# GSM RF Frequency Calculator

A Python-based GSM RF frequency calculator supporting **GSM 900, DCS 1800, and PCS 1900** uplink-to-downlink frequency conversions.

The application calculates downlink frequencies using the appropriate duplex spacing and validates input frequencies against the selected band's uplink range.

## Features

- Supports GSM 900, DCS 1800, and PCS 1900.
- Automatically selects the correct duplex spacing.
- Validates uplink frequency ranges.
- Rejects unsupported GSM bands.
- Allows multiple calculations in one session.
- Displays results to two decimal places.
- Provides a command-line interface.

## Supported GSM Frequency Bands

| GSM Band | Uplink Range (MHz) | Downlink Range (MHz) | Duplex Spacing |
|---|---|---|---|
| GSM 900 | 890–915 | 935–960 | 45 MHz |
| DCS 1800 | 1710–1785 | 1805–1880 | 95 MHz |
| PCS 1900 | 1850–1910 | 1930–1990 | 80 MHz |

## Calculation Formula

Downlink Frequency = Uplink Frequency + Duplex Spacing

**Example — GSM 900**

Uplink frequency: 900.20 MHz

Duplex spacing: 45 MHz

Calculated downlink: **945.20 MHz**

## Example Program Output

```text
GSM RF Frequency Calculator
Enter GSM band (900, 1800, 1900): 1800
Enter uplink frequency (MHz): 1750.0

----------------------------------------
GSM RF FREQUENCY RESULTS
----------------------------------------
GSM Band          : 1800
Uplink Frequency  : 1750.00 MHz
Downlink Frequency: 1845.00 MHz
Duplex Spacing    : 95 MHz
----------------------------------------

Calculate another frequency? (yes/no): no
GSM calculation session completed
```

## How to Run

1. Install Python 3.
2. Download or clone this repository.
3. Open the project in PyCharm or another Python development environment.
4. Run the file `gsm_rf_calculator.py`.

Alternatively, open a terminal in the project directory and enter:

```bash
python gsm_rf_calculator.py
```

No external Python packages are required.

## Validation and Testing

The calculator has been manually tested using the following cases:

| GSM Band | Uplink (MHz) | Expected Downlink (MHz) |
|---|---|---|
| GSM 900 | 900.20 | 945.20 |
| DCS 1800 | 1750.00 | 1845.00 |
| PCS 1900 | 1880.50 | 1960.50 |

Additional tests confirmed that the program rejects unsupported bands and uplink frequencies outside the selected frequency range.

**Limitation:** The current version performs band-level frequency validation. It does not yet verify individual ARFCN channel assignments or exact channel-center frequencies.

## Project Background

This project was inspired by my experience in GSM mobile phone RF troubleshooting at Siemens Mobile Service Centre.

During RF testing and diagnostics, calculating the corresponding downlink frequency from a known uplink frequency was a useful part of understanding GSM frequency relationships.

I developed this calculator as a practical Python learning project, combining electronics engineering knowledge with programming fundamentals, conditional logic, dictionaries, loops, and input validation.

## Future Enhancements

- ARFCN-to-frequency conversion.
- Channel-center frequency validation.
- Additional frequency bands.
- Graphical user interface (GUI).
- Standalone Windows application.

## Author

Harvey Ferrer

Electronics Engineering | Failure Analysis | Quality Engineering | Python Learning

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.


## Graphical User Interface (GUI v2.1)

The GSM RF Frequency Calculator also includes a Windows graphical user interface developed using Python Tkinter.

### GUI Features

- Dropdown selection for GSM 900, DCS 1800, and PCS 1900.
- Automatic display of the valid uplink frequency range.
- Uplink-to-downlink frequency calculations.
- Automatic duplex spacing selection.
- Input validation with error messages.
- Calculate and Clear buttons.
- Enter-key shortcut for calculations.
- Formatted frequency results.

### How to Run the GUI

1. Install Python 3 with Tkinter support.
2. Download or clone this repository.
3. Open the project folder in PyCharm or another Python environment.
4. Run `gsm_rf_gui.py`.

Alternatively, open a terminal in the project directory and execute:

```bash
python gsm_rf_gui.py
```

The graphical calculator will open in a separate Windows application window.

### Example Calculation

**Selected band:** GSM 900

**Uplink frequency:** 900.20 MHz

**Duplex spacing:** 45 MHz

**Calculated downlink:** 945.20 MHz

### GUI Screenshot

![GSM RF Frequency Calculator GUI v2.1](gsm_rf_gui_v2_1.png)

### GUI Version

Version 2.1 — Tkinter desktop application.


## Windows Executable — Build Status

The GSM RF Frequency Calculator GUI v2.1 was successfully packaged into a Windows executable using PyInstaller 6.22.3.

**Current status:**

- Executable build: Successful.
- Microsoft Defender custom scan: Completed with zero threats detected.
- Windows Smart App Control: Blocked the unsigned executable.
- Standalone execution testing: Pending.

The executable is currently unsigned. Windows Smart App Control may block applications that are not signed or recognized as trusted.

**Recommended method to run the GUI:**

```powershell
python gsm_rf_gui.py
```

This launches the tested Tkinter application using an installed Python interpreter.

**Future enhancement:** Investigate trusted code signing and verify compatibility with Windows Smart App Control before distributing the standalone executable.

Windows security protections should remain enabled.

**Release status:** Python command-line calculator v1.0 and Tkinter GUI v2.1 are published. Standalone Windows executable distribution is pending.
