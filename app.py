
import tkinter as tk
from tkinter import ttk, messagebox
import gspread
import qrcode
from PIL import Image, ImageTk
from urllib.parse import urlencode
from datetime import datetime

# ---------------------------------
# CONFIGURATION
# ---------------------------------

DEFAULT_MEMBERSHIP = 1000

#UPI_ID = "yourupi@okaxis"  # Replace with actual UPI ID
#PAYEE_NAME = "Saraswati Puja 2027"

GOOGLE_SHEET_ID = "YOUR_GOOGLE_SHEET_ID"

# ---------------------------------
# GOOGLE SHEETS CONNECTION
# ---------------------------------

def connect_google_sheet():

    gc = gspread.service_account(
        filename="C:\\PYTHON CODE\\Application created using streamlit\\saraswati pujo app\\credential.json"
    )

    sheet = gc.open_by_key(
        "1UtipOMeK1f0qmZu27m_sSLWo5AgAMhgkzUSK_GVU7no"
    ).sheet1

    return sheet


# ---------------------------------
# MEMBERSHIP FUNCTION
# ---------------------------------

def saraswati_pujo_ks(num1):

    result = num1
    return result


# ---------------------------------
# MAIN WINDOW
# ---------------------------------

root = tk.Tk()

root.title("Saraswati Puja 2027 Membership")
root.geometry("600x750")
root.configure(bg="#F2F4F8")

# ---------------------------------
# TITLE
# ---------------------------------

title = tk.Label(
    root,
    text="🙏 Saraswati Puja 2027",
    font=("Arial", 23, "bold"),
    bg="#F2F4F8",
    fg="#243B64"
)

title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Membership Registration Form",
    font=("Arial", 15, "bold"),
    bg="#F2F4F8"
)

subtitle.pack(pady=5)


# ---------------------------------
# INPUT FRAME
# ---------------------------------

frame = tk.Frame(
    root,
    bg="white",
    padx=25,
    pady=20
)

frame.pack(padx=30, pady=15, fill="x")


# Member name
tk.Label(
    frame,
    text="Enter Member Name",
    font=("Arial", 11),
    bg="white"
).pack(anchor="w")

name_entry = ttk.Entry(
    frame,
    font=("Arial", 12)
)

name_entry.pack(fill="x", pady=8)


# Phone number
tk.Label(
    frame,
    text="Enter Phone Number",
    font=("Arial", 11),
    bg="white"
).pack(anchor="w", pady=(10, 0))

phone_entry = ttk.Entry(
    frame,
    font=("Arial", 12)
)

phone_entry.pack(fill="x", pady=8)


# Default membership
tk.Label(
    frame,
    text="Default Membership Amount: ₹1000",
    font=("Arial", 12, "bold"),
    fg="blue",
    bg="white"
).pack(pady=15)


# Extra contribution
tk.Label(
    frame,
    text="Enter Extra Contribution (₹)",
    font=("Arial", 11),
    bg="white"
).pack(anchor="w")

extra_entry = ttk.Entry(
    frame,
    font=("Arial", 12)
)

extra_entry.insert(0, "0")

extra_entry.pack(fill="x", pady=8)


# ---------------------------------
# TOTAL MEMBERSHIP
# ---------------------------------

total_label = tk.Label(
    frame,
    text="Total Membership: ₹1000",
    font=("Arial", 15, "bold"),
    fg="green",
    bg="white"
)

total_label.pack(pady=15)


def calculate_total():

    try:

        extra = int(extra_entry.get())

        if extra < 0:
            raise ValueError

        total = DEFAULT_MEMBERSHIP + extra

        total_label.config(
            text=f"Total Membership: ₹{total:,}"
        )

    except ValueError:

        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid non-negative amount."
        )


# ---------------------------------
# QR CODE WINDOW
# ---------------------------------

def generate_qr():

    global qr_photo

    try:

        extra = int(extra_entry.get())

        if extra < 0:
            raise ValueError

        total = DEFAULT_MEMBERSHIP + extra

    except ValueError:

        messagebox.showerror(
            "Invalid Amount",
            "Please enter a valid extra contribution."
        )

        return

    # UPI payment URL
    upi_params = {
        "pa": UPI_ID,
        "pn": PAYEE_NAME,
        "am": f"{total:.2f}",
        "cu": "INR",
        "tn": "Saraswati Puja 2027 Membership"
    }

    upi_link = "upi://pay?" + urlencode(upi_params)

    # Generate QR
    qr = qrcode.make(upi_link)

    qr = qr.resize((220, 220))

    qr_photo = ImageTk.PhotoImage(qr)

    # Open QR window
    qr_window = tk.Toplevel(root)

    qr_window.title("UPI Payment")
    qr_window.geometry("350x470")
    qr_window.configure(bg="white")

    tk.Label(
        qr_window,
        text="Saraswati Puja 2027",
        font=("Arial", 17, "bold"),
        bg="white"
    ).pack(pady=15)

    tk.Label(
        qr_window,
        text=f"Total Amount: ₹{total:,}",
        font=("Arial", 15, "bold"),
        fg="green",
        bg="white"
    ).pack(pady=10)

    qr_label = tk.Label(
        qr_window,
        image=qr_photo,
        bg="white"
    )

    qr_label.image = qr_photo
    qr_label.pack(pady=15)

    tk.Label(
        qr_window,
        text="Scan using Google Pay / PhonePe / Paytm",
        font=("Arial", 10),
        bg="white"
    ).pack(pady=10)

    tk.Label(
        qr_window,
        text="Complete payment before submitting UTR.",
        font=("Arial", 10),
        fg="blue",
        bg="white"
    ).pack(pady=5)


# ---------------------------------
# TRANSACTION REFERENCE
# ---------------------------------

tk.Label(
    frame,
    text="UPI Transaction Reference Number",
    font=("Arial", 11),
    bg="white"
).pack(anchor="w", pady=(15, 0))

utr_entry = ttk.Entry(
    frame,
    font=("Arial", 12)
)

utr_entry.pack(fill="x", pady=8)


# ---------------------------------
# GENERATE QR BUTTON
# ---------------------------------

qr_button = tk.Button(
    frame,
    text="Generate Payment QR",
    command=generate_qr,
    bg="#2563EB",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=10,
    pady=10
)

qr_button.pack(fill="x", pady=12)


# ---------------------------------
# SAVE MEMBERSHIP RECORD
# ---------------------------------

def save_membership():

    name = name_entry.get().strip()
    phone = phone_entry.get().strip()
    utr = utr_entry.get().strip()

    try:

        extra = int(extra_entry.get())

        if extra < 0:
            raise ValueError

    except ValueError:

        messagebox.showerror(
            "Error",
            "Enter a valid non-negative extra amount."
        )

        return

    if not name:

        messagebox.showerror(
            "Error",
            "Please enter member name."
        )

        return

    if not phone.isdigit() or len(phone) != 10:

        messagebox.showerror(
            "Error",
            "Please enter a valid 10-digit phone number."
        )

        return

    if not utr:

        messagebox.showerror(
            "Error",
            "Please enter UPI transaction reference number."
        )

        return

    total = DEFAULT_MEMBERSHIP + extra

    try:

        sheet = connect_google_sheet()

        sheet.append_row([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            name,
            phone,
            DEFAULT_MEMBERSHIP,
            extra,
            total,
            utr,
            "Pending Verification"
        ])

        messagebox.showinfo(
            "Success",
            f"Membership saved successfully!\n\n"
            f"Member: {name}\n"
            f"Total Amount: ₹{total}\n"
            f"Payment Status: Pending Verification"
        )

        # Clear fields
        name_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        extra_entry.delete(0, tk.END)
        extra_entry.insert(0, "0")
        utr_entry.delete(0, tk.END)

        total_label.config(
            text="Total Membership: ₹1000"
        )

    except Exception as e:

        messagebox.showerror(
            "Google Sheets Error",
            str(e)
        )


# ---------------------------------
# SAVE BUTTON
# ---------------------------------

save_button = tk.Button(
    frame,
    text="Save Membership Record",
    command=save_membership,
    bg="#16A34A",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=10,
    pady=12
)

save_button.pack(fill="x", pady=15)


# ---------------------------------
# FOOTER
# ---------------------------------

tk.Label(
    root,
    text="Thank you for supporting Saraswati Puja 2027 🙏",
    font=("Arial", 10),
    bg="#F2F4F8",
    fg="#555555"
).pack(pady=15)


# ---------------------------------
# RUN APPLICATION
# ---------------------------------

root.mainloop()

