import tkinter as tk

def calculate():
    # Get inputs and convert to numbers
    p = float(entry_p.get())
    t = float(entry_t.get())
    r = float(entry_r.get())
    
    # Calculate interest
    si = (p * t * r) / 100
    ci = p * ((1 + r / 100) ** t) - p
    
    # Update result labels
    lbl_si.config(text=f"Simple Interest: {si:.2f}")
    lbl_ci.config(text=f"Compound Interest: {ci:.2f}")

# Setup window
root = tk.Tk()
root.title("Interest Calculator")

# Input fields and labels
tk.Label(root, text="Principal:").pack()
entry_p = tk.Entry(root)
entry_p.pack()

tk.Label(root, text="Time (Years):").pack()
entry_t = tk.Entry(root)
entry_t.pack()

tk.Label(root, text="Rate (%):").pack()
entry_r = tk.Entry(root)
entry_r.pack()

# Calculate button
tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

# Output labels
lbl_si = tk.Label(root, text="Simple Interest: ")
lbl_si.pack()
lbl_ci = tk.Label(root, text="Compound Interest: ")
lbl_ci.pack()

root.mainloop()