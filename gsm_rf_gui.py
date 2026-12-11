"""GSM RF Frequency Calculator v2.1 — Tkinter desktop GUI.

Band-level uplink/downlink conversion. Does not validate ARFCN channel centers.
"""

import math
import tkinter as tk
from tkinter import messagebox, ttk

BANDS = {
    "GSM 900": (45.0, 890.0, 915.0),
    "DCS 1800": (95.0, 1710.0, 1785.0),
    "PCS 1900": (80.0, 1850.0, 1910.0),
}

BG = "#eef2f7"
WHITE = "#ffffff"
BLUE = "#1764d8"
DARK = "#183153"
GREEN = "#15803d"
GREY = "#64748b"


def calculate_downlink(band: str, uplink_text: str) -> tuple[float, float, float]:
    """Return (uplink, downlink, spacing), or raise ValueError."""
    if band not in BANDS:
        raise ValueError("Select a supported GSM band.")
    spacing, minimum, maximum = BANDS[band]
    try:
        uplink = float(uplink_text.strip())
    except ValueError as exc:
        raise ValueError("Please enter a valid numeric frequency.") from exc
    if not math.isfinite(uplink):
        raise ValueError("Please enter a finite numeric frequency.")
    if not minimum <= uplink <= maximum:
        raise ValueError(
            f"{band} supports uplink frequencies from "
            f"{minimum:g} to {maximum:g} MHz."
        )
    return uplink, uplink + spacing, spacing


def main() -> None:
    window = tk.Tk()
    window.title("GSM RF Frequency Calculator v2.1")
    window.configure(bg=BG)
    window.resizable(True, True)

    style = ttk.Style(window)
    style.theme_use("clam")
    style.configure("TCombobox", padding=5)

    def reset_results() -> None:
        uplink_result.config(text="-- MHz")
        downlink_result.config(text="-- MHz")
        status_label.config(text="Ready for calculation", fg=GREY)

    def update_band(event=None) -> None:
        band = band_selection.get()
        spacing, low, high = BANDS[band]
        range_label.config(text=f"Valid uplink: {low:g}–{high:g} MHz")
        spacing_label.config(text=f"{spacing:g} MHz")
        reset_results()

    def clear_all() -> None:
        band_selection.set("GSM 900")
        frequency_entry.delete(0, tk.END)
        update_band()
        frequency_entry.focus_set()

    def calculate(event=None) -> None:
        try:
            uplink, downlink, _ = calculate_downlink(
                band_selection.get(), frequency_entry.get()
            )
        except ValueError as exc:
            reset_results()
            messagebox.showerror("Invalid Frequency", str(exc), parent=window)
            return
        uplink_result.config(text=f"{uplink:.2f} MHz")
        downlink_result.config(text=f"{downlink:.2f} MHz")
        status_label.config(text="Calculation completed successfully", fg=GREEN)

    header = tk.Frame(window, bg=DARK)
    header.pack(fill="x")
    tk.Label(
        header, text="GSM RF FREQUENCY CALCULATOR",
        font=("Segoe UI", 16, "bold"), fg=WHITE, bg=DARK
    ).pack(pady=(12, 2))
    tk.Label(
        header, text="GSM 900  |  DCS 1800  |  PCS 1900",
        font=("Segoe UI", 10), fg="#c7d8f1", bg=DARK
    ).pack(pady=(0, 12))

    input_panel = tk.Frame(window, bg=WHITE, padx=20, pady=12)
    input_panel.pack(fill="x", padx=16, pady=(12, 6))
    tk.Label(
        input_panel, text="Select GSM Band", font=("Segoe UI", 11, "bold"),
        bg=WHITE, fg=DARK
    ).pack(anchor="w")
    band_selection = ttk.Combobox(
        input_panel, values=list(BANDS), state="readonly",
        font=("Segoe UI", 11)
    )
    band_selection.set("GSM 900")
    band_selection.pack(fill="x", pady=(4, 3))
    range_label = tk.Label(
        input_panel, text="Valid uplink: 890–915 MHz", font=("Segoe UI", 9),
        bg=WHITE, fg=GREY
    )
    range_label.pack(anchor="w", pady=(0, 12))
    tk.Label(
        input_panel, text="Enter Uplink Frequency (MHz)",
        font=("Segoe UI", 11, "bold"), bg=WHITE, fg=DARK
    ).pack(anchor="w")
    frequency_entry = ttk.Entry(input_panel, font=("Segoe UI", 12))
    frequency_entry.pack(fill="x", pady=(4, 11))

    buttons = tk.Frame(input_panel, bg=WHITE)
    buttons.pack(fill="x")
    tk.Button(
        buttons, text="CALCULATE", font=("Segoe UI", 10, "bold"),
        bg=BLUE, fg=WHITE, activebackground="#1252b4",
        activeforeground=WHITE, relief="flat", cursor="hand2", command=calculate
    ).pack(side="left", expand=True, fill="x", padx=(0, 5), ipady=7)
    tk.Button(
        buttons, text="CLEAR", font=("Segoe UI", 10, "bold"),
        bg="#e2e8f0", fg=DARK, relief="flat", cursor="hand2", command=clear_all
    ).pack(side="left", expand=True, fill="x", padx=(5, 0), ipady=7)

    result_panel = tk.Frame(window, bg=WHITE, padx=20, pady=11)
    result_panel.pack(fill="x", padx=16, pady=(0, 8))
    tk.Label(
        result_panel, text="FREQUENCY CALCULATION RESULTS",
        font=("Segoe UI", 11, "bold"), bg=WHITE, fg=DARK
    ).pack(anchor="w", pady=(0, 9))

    # Two small results in one row, downlink prominently below.
    summary = tk.Frame(result_panel, bg=WHITE)
    summary.pack(fill="x", pady=(0, 8))
    left = tk.Frame(summary, bg=WHITE)
    left.pack(side="left", expand=True, fill="x")
    right = tk.Frame(summary, bg=WHITE)
    right.pack(side="left", expand=True, fill="x")
    tk.Label(
        left, text="UPLINK FREQUENCY", font=("Segoe UI", 9, "bold"),
        bg=WHITE, fg=GREY
    ).pack(anchor="w")
    uplink_result = tk.Label(
        left, text="-- MHz", font=("Segoe UI", 16, "bold"),
        bg=WHITE, fg=DARK
    )
    uplink_result.pack(anchor="w", pady=(2, 0))
    tk.Label(
        right, text="DUPLEX SPACING", font=("Segoe UI", 9, "bold"),
        bg=WHITE, fg=GREY
    ).pack(anchor="w")
    spacing_label = tk.Label(
        right, text="45 MHz", font=("Segoe UI", 16, "bold"),
        bg=WHITE, fg=DARK
    )
    spacing_label.pack(anchor="w", pady=(2, 0))

    tk.Frame(result_panel, bg="#dce4ee", height=1).pack(fill="x", pady=(3, 9))
    tk.Label(
        result_panel, text="DOWNLINK FREQUENCY", font=("Segoe UI", 9, "bold"),
        bg=WHITE, fg=GREY
    ).pack(anchor="w")
    downlink_result = tk.Label(
        result_panel, text="-- MHz", font=("Segoe UI", 19, "bold"),
        bg=WHITE, fg=BLUE
    )
    downlink_result.pack(anchor="w", pady=(2, 8))
    status_label = tk.Label(
        result_panel, text="Ready for calculation", font=("Segoe UI", 10),
        bg=WHITE, fg=GREY
    )
    status_label.pack(anchor="w")

    band_selection.bind("<<ComboboxSelected>>", update_band)
    frequency_entry.bind("<KeyRelease>", lambda event: (
        None if event.keysym in ("Return", "KP_Enter") else reset_results()
    ))
    window.bind("<Return>", calculate)
    window.bind("<KP_Enter>", calculate)
    frequency_entry.focus_set()

    # Size according to actual contents. The compact layout avoids oversized
    # vertical margins; keep resizing available for different displays.
    window.update_idletasks()
    req_w = max(510, window.winfo_reqwidth())
    req_h = window.winfo_reqheight() + 12
    window.geometry(f"{req_w}x{req_h}")
    window.minsize(460, req_h)
    window.mainloop()


if __name__ == "__main__":
    main()
