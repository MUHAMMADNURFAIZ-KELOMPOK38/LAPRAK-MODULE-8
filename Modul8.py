import tkinter as tk
from tkinter import messagebox

def hitung_total():
    try:
        item = entry_item.get()
        jumlah = int(entry_jumlah.get())

        if item == "Nasi Goreng":
            harga = 15000
        elif item == "Ayam Geprek":
            harga = 18000
        elif item == "Es Teh":
            harga = 5000
        elif item == "Kopi Susu":
            harga = 10000
        else:
            messagebox.showerror("Error", "Menu tidak tersedia!")
            return

        total = harga * jumlah
        
        listbox_hasil.insert(tk.END, f"{item} x{jumlah} = Rp {total}")
    except:
        messagebox.showerror("Error", "Masukkan jumlah yang benar!")

def clear_list():
    listbox_hasil.delete(0, tk.END)

root = tk.Tk()
root.title("Program Kasir GUI - Kelompok 38")
root.geometry("400x400")

label_title = tk.Label(root, text="Program Kasir (GUI) - Kelompok 38", font=("Arial", 14, "bold"))
label_title.pack(pady=10)

label_item = tk.Label(root, text="Nama Menu:")
label_item.pack()
entry_item = tk.Entry(root)
entry_item.pack()

label_jumlah = tk.Label(root, text="Jumlah:")
label_jumlah.pack()
entry_jumlah = tk.Entry(root)
entry_jumlah.pack()

btn_hitung = tk.Button(root, text="Hitung Total", command=hitung_total, bg="yellow")
btn_hitung.pack(pady=10)

listbox_hasil = tk.Listbox(root, width=50, height=10)
listbox_hasil.pack()

btn_clear = tk.Button(root, text="Clear", command=clear_list, bg="lightblue")
btn_clear.pack(pady=5)

watermark = tk.Label(root, text="© Kelompok XX", fg="gray")
watermark.pack(side="bottom")

root.mainloop()
