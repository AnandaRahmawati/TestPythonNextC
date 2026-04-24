import tkinter as tk
from tkinter import messagebox

window = tk.Tk()
window.title("Discount Calculator")
window.geometry("600x300")
window.resizable(False, False)

FONT_LABEL = ("Arial", 11)
FONT_BUTTON = ("Arial", 10)
FONT_RESULT = ("Arial", 11)

# Original Price
label_original = tk.Label(window, text="Original Price:", font=FONT_LABEL)
label_original.pack(pady=(20, 5))

entry_price = tk.Entry(window, font=FONT_LABEL, width=20, justify="center")
entry_price.pack(pady=5)

# Discount
label_discount = tk.Label(window, text="Discount (%):", font=FONT_LABEL)
label_discount.pack(pady=5)

entry_discount = tk.Entry(window, font=FONT_LABEL, width=20, justify="center")
entry_discount.pack(pady=5)


def calculate_discount():
    try:
        original_price = float(entry_price.get())
        discount_percent = float(entry_discount.get())

        discount_amount = original_price * (discount_percent / 100)
        final_price = original_price - discount_amount

        label_result.config(text=f"Final Price: Rp. {final_price:,.2f}")
    except ValueError:
        messagebox.showerror("Error", "Please enter numbers only!")


# Button
button_calculate = tk.Button(
    window,
    text="Calculate",
    font=FONT_BUTTON,
    width=12,
    command=calculate_discount
)
button_calculate.pack(pady=15)

# Result
label_result = tk.Label(
    window,
    text="Final Price: Rp. 0.00",
    font=FONT_RESULT
)
label_result.pack(pady=10)

window.mainloop()