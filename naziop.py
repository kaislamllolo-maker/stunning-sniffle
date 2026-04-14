import tkinter as  tk 
from tkinter import ttk, messagebox
class Naziop:
    def __init__(self, root):
        self.root = root
        self.root.title("Naziop")
        self.men_item = {'fries meal':2,'lunch meal':3, 'burger meal':4, 'pizza meal':5, 'sandwich meal':3}
        self.exchange_rate = 82
        self.setup_background(root)
        frame = ttk.Frame(root)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        ttk.Label(frame, text="Welcome to Naziop", font=("Arial", 20)).grid(row=0, column=0, columnspan=2, pady=10)
        self.menue_lbel = {}
        self.menue_qty = {}
        for i, (item, price) in enumerate(self.men_item.items()):
            label = ttk.Label(frame, text=f"{item} - ${price}", font=("Arial", 14))
            label.grid(row=i+1, column=0, columnspan=2, padx=10, pady=5)
            self.menue_lbel[item] = label
            qty_entry = ttk.Entry(frame, width=5)
            qty_entry.grid(row=i+1, column=2, padx=10, pady=5)
            self.menue_qty[item] = qty_entry
            self.currency_var = tk.StringVar()
            ttk.Label(frame, text="Select Currency:", font=("Arial", 14)).grid(row=len(self.men_item)+1, column=0, padx=10, pady=5)
        currency_dropdown = ttk.Combobox(frame, textvariable=self.currency_var, values=["USD", "NPR"], state="readonly")
        currency_dropdown.grid(row=len(self.men_item)+1, column=1, padx=10, pady=5)
        currency_dropdown.current(0)
        self.currency_var.trace("w", self.update_prices)
        order_button = ttk.Button(frame, text="Place Order", command=self.place_order)
        order_button.grid(row=len(self.men_item)+2, column=0, columnspan=3, pady=10)
    def setup_background(self, root):
        bg_width = 800,600
        canvas = tk.Canvas(root, width=bg_width[0], height=bg_width[1])
        canvas.pack()
        original_image = tk.PhotoImage(file="background.png")
        background_image = original_image.subsample(max(1, original_image.width() // bg_width[0]), max(1, original_image.height() // bg_width[1]))
        canvas.create_image(0, 0, anchor=tk.NW, image=background_image)
        canvas.image = background_image
    def update_prices(self, *args):
        currency = self.currency_var.get()
        for item, label in self.menue_lbel.items():
            price = self.men_item[item] *item 
            label.config(text=f"{item} - {price} {currency}")
    def place_order(self):
        total = 0
        order_summary = "Order Summary:\n"
        currency = self.currency_var.get()
        symbol = "$" if currency == "USD" else "NPR"
        rate = self.exchange_rate if currency == "NPR" else 1
        for item, qty_entry in self.menue_qty.items():
    
            qty = int(qty_entry.get())
            if qty > 0:
                item_total = self.men_item[item] * qty * rate
                total += item_total
                if qty > 0:
                    order_summary += f"{item}: {qty} x ${self.men_item[item]} = ${item_total:.2f}\n"
                    if total > 0:
                        order_summary += f"\nTotal: {symbol}{total:.2f}"
                        messagebox.showinfo("Order Summary", order_summary)
                    else:
                        messagebox.showinfo("Order Summary", "No items selected.")
if __name__ == "__main__":
    root = tk.Tk()
    app = Naziop(root)
    root.mainloop()